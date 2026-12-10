"""Integration checks using temporary studios, the real registry, and loopback adapters."""
import base64
import io
import json
import secrets
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
import zipfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import adapters
from .__main__ import Handler, command
from .production import decision, transition
from .storage import Studio, entries, skills, snapshot, tasks


def upload(name, content):
    return {"name": name, "data": base64.b64encode(content.encode()).decode()}


class Fixture(BaseHTTPRequestHandler):
    def do_POST(self):
        msg = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/api/chat":
            body = {"message": {"content": "Fixture handoff"}, "prompt_eval_count": 3, "eval_count": 2}
        else:
            results = {"initialize": {"protocolVersion": "2025-03-26"},
                       "notifications/initialized": {}, "tools/list": {"tools": [{"name": "scene_info"}]},
                       "tools/call": {"content": [{"type": "text", "text": "fixture scene"}]}}
            body = {"id": msg.get("id"), "result": results[msg["method"]]}
        raw = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        pass


class StudioTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.studio = Studio(Path(self.temp.name))
        self.pid = self.cmd("create", name="Test cell", selected=["industrial-domain-researcher"],
                            concept="Inspect station A", retries=1)

    def cmd(self, op, **params):
        with self.studio.connect(True) as db:
            return command(self.studio, db, {"project": getattr(self, "pid", ""), "op": op, **params})

    def data(self):
        with self.studio.connect() as db:
            return snapshot(db, self.pid)

    def gate(self, verdict="Approve"):
        self.cmd("decision", id="STAGE-1", decision=verdict, actor="Fixture owner", evidence="Test record")

    def task(self, act, actor="Author", **params):
        self.cmd("task", task=self.data()["tasks"][0]["id"], action=act, actor=actor, **params)

    def submit(self):
        self.task("start")
        tid = self.data()["tasks"][0]["id"]
        aid = self.cmd("upload", task=tid, actor="Author", **upload("result.md", "Check station A"))
        self.task("submit")
        return aid

    def server(self, handler):
        http = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        http.studio, http.command_lock, http.token = self.studio, threading.RLock(), secrets.token_hex(32)
        thread = threading.Thread(target=http.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(http.server_close)
        self.addCleanup(http.shutdown)
        return http, f"http://127.0.0.1:{http.server_port}"

    def test_dependency_handoff_and_independent_review(self):
        with self.assertRaisesRegex(ValueError, "approval"):
            self.task("start")
        self.gate()
        aid = self.submit()
        with self.assertRaisesRegex(ValueError, "independent"):
            self.task("accept", evidence="Self review")
        self.task("accept", "Reviewer", evidence="Matched against source")
        downstream = self.data()["tasks"][1]
        self.cmd("task", action="start", actor="Researcher", task=downstream["id"])
        self.assertIn(aid, self.data()["tasks"][1]["inputs"])
        self.assertIn("ArtifactTransferred", {e["type"] for e in self.data()["events"]})

    def test_retraction_blocks_acceptance(self):
        self.gate()
        self.submit()
        self.gate("Defer")
        with self.assertRaisesRegex(ValueError, "approval"):
            self.task("accept", "Reviewer", evidence="Checked")

    def test_correction_limit_and_artifact_history(self):
        self.gate()
        self.submit()
        self.task("reject", "Reviewer", evidence="Missing value")
        self.task("retry")
        self.assertFalse(self.data()["tasks"][0]["outputs"])
        self.submit()
        self.task("reject", "Reviewer", evidence="Still missing")
        with self.assertRaisesRegex(ValueError, "Retry limit"):
            self.task("retry")
        self.assertEqual([a["version"] for a in self.data()["artifacts"] if a["name"] == "result.md"], [2, 1])

    def test_restart_and_project_export_isolation(self):
        other = self.cmd("create", name="Other", concept="Private sibling", selected=[])
        self.studio = Studio(self.studio.home)
        with self.studio.connect() as db, zipfile.ZipFile(io.BytesIO(self.studio.package(db, self.pid))) as archive:
            manifest = json.loads(archive.read("manifest.json"))
            self.assertTrue(all(a["project"] == self.pid for a in manifest["artifacts"]))
            self.assertNotIn(other, archive.read("manifest.json").decode())
            self.assertEqual(len(skills(db)), 79)
            self.assertEqual(len(self.studio.catalog["stages"]), 13)

    def test_import_snapshot_and_path_guard(self):
        name = "fixture-skill"
        self.cmd("import", **upload("SKILL.md", "---\nname: fixture-skill\ndescription: Review a fixture\n---\nReview its contents."))
        with self.assertRaisesRegex(ValueError, "Disabled"):
            self.cmd("workflow", selected=[name])
        self.cmd("skill", name=name, stage=1, enabled=True, dependencies=[])
        self.cmd("workflow", selected=[name])
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("../outside", "x")
        with self.assertRaisesRegex(ValueError, "Unsafe archive"):
            entries(buf.getvalue())

    def test_demo_is_separate_and_labeled(self):
        demo = self.cmd("demo")
        with self.studio.connect() as db:
            self.assertTrue(snapshot(db, demo)["project"]["demo"])
        self.assertTrue(all(t["attempt"] == 0 for t in self.data()["tasks"]))

    def test_http_idempotency_and_scope(self):
        http, url = self.server(Handler)
        body = json.dumps({"op":"create", "name":"HTTP test", "selected":[], "request_id":"repeat"}).encode()
        req = urllib.request.Request(url+"/api/command", data=body, headers={"Content-Type":"application/json"})
        with self.assertRaises(urllib.error.HTTPError):
            urllib.request.urlopen(req)
        req.add_header("Origin", url)
        req.add_header("X-Studio-Token", http.token)
        def send():
            with urllib.request.urlopen(req) as reply:
                return json.load(reply)["result"]
        pid = send()
        self.assertEqual(send(), pid)
        aid = self.data()["artifacts"][0]["id"]
        with self.assertRaises(urllib.error.HTTPError):
            urllib.request.urlopen(f"{url}/api/preview?project={pid}&id={aid}")

    def test_loopback_provider_job_and_token_accounting(self):
        _, url = self.server(Fixture)
        cfg = {"kind":"ollama", "url":url, "model":"fixture", "max_output":10}
        (self.studio.home/"connections.json").write_text(json.dumps({"providers":{"local":cfg},"mcp":{}}))
        self.gate()
        tid = self.data()["tasks"][0]["id"]
        with self.assertRaisesRegex(ValueError, "Confirm"):
            adapters.job(self.studio,self.pid,tid,"Operator","local",False)
        adapters.job(self.studio,self.pid,tid,"Operator","local",True)
        deadline = time.monotonic()+8
        while time.monotonic()<deadline and self.data()["tasks"][0]["status"]=="Running":
            time.sleep(.03)
        snap=self.data()
        self.assertEqual(snap["tasks"][0]["status"],"In review")
        self.assertEqual(next(e for e in snap["events"] if e["type"]=="ProviderReturned")["meta"]["tokens"],5)

    def test_mcp_handshake_and_permissions(self):
        _, url = self.server(Fixture)
        cfg = {"url":url,"allowed_tools":["scene_info"]}
        self.assertEqual(adapters.mcp(cfg,True,"probe")["tools"][0]["name"],"scene_info")
        self.assertEqual(adapters.mcp(cfg,True,"call",{"name":"scene_info","arguments":{}})["content"][0]["text"],"fixture scene")
        with self.assertRaisesRegex(ValueError,"permissions"):
            adapters.mcp(cfg,True,"call",{"name":"unlisted","arguments":{}})
        with self.assertRaisesRegex(ValueError,"online mode"):
            adapters.route({"url":"https://example.com"},True)

    def test_task_specific_approval_blocks_and_releases(self):
        self.gate()
        task_id=self.data()["tasks"][0]["id"]
        gate=self.cmd("requestApproval",task=task_id,actor="Lead",title="Fixture requirement",
                      category="Requirements",risks="Unconfirmed procedure")
        self.assertEqual(self.data()["tasks"][0]["status"],"Awaiting Approval")
        self.cmd("decision",id=gate,decision="Approve with conditions",actor="Owner",evidence="Pending check")
        with self.assertRaisesRegex(ValueError,"approval"):
            self.task("start")
        self.cmd("decision",id=gate,decision="Approve",actor="Owner",evidence="Condition checked")
        aid=self.submit()
        self.task("accept","Reviewer",evidence="Measured fixture",score=91,review_skill="vr-functional-qa-engineer")
        snap=self.data()
        self.assertEqual(next(a for a in snap["artifacts"] if a["id"]==aid)["review_status"],"Accepted")
        self.assertEqual(next(e for e in snap["events"] if e["type"]=="ValidationCompleted")["meta"]["score"],91)

    def test_project_offline_policy_overrides_connected_studio(self):
        self.cmd("settings",offline=False)
        self.cmd("editProject",name="Offline fixture",mode="Offline")
        cfg={"providers":{"test":{"kind":"openai","url":"https://example.com","model":"unused"}},"mcp":{}}
        (self.studio.home/"connections.json").write_text(json.dumps(cfg))
        with self.assertRaisesRegex(ValueError,"online mode"):
            adapters.job(self.studio,self.pid,self.data()["tasks"][0]["id"],"Owner","test",True)

    def test_stdio_tool_discovery(self):
        import sys
        self.assertIsNotNone(sys.executable)
        fixture=self.studio.home/"fixture.py"
        fixture.write_text(
            'import json,sys\n'
            'for line in sys.stdin:\n'
            ' msg=json.loads(line)\n'
            ' if "id" in msg:\n'
            '  result={"protocolVersion":"2025-03-26"} if msg["method"]=="initialize" else {"tools":[{"name":"inspect_fixture"}]}\n'
            '  print(json.dumps({"jsonrpc":"2.0","id":msg["id"],"result":result}),flush=True)\n')
        cfg={"transport":"stdio","executable":sys.executable,"arguments":["-B",str(fixture)]}
        with self.assertRaisesRegex(ValueError,"connected mode"):
            adapters.mcp(cfg,True,"probe")
        self.assertEqual(adapters.mcp(cfg,False,"probe")["tools"][0]["name"],"inspect_fixture")

    def test_data_directory_lock(self):
        from .__main__ import exclusive_home
        with exclusive_home(self.studio.home):
            with self.assertRaises(SystemExit), exclusive_home(self.studio.home):
                pass
        with exclusive_home(self.studio.home):
            pass

    def test_pause_resume_preserves_attempt(self):
        self.gate()
        self.task("start")
        self.task("pause",evidence="Operator checkpoint")
        self.task("resume")
        self.task("start")
        self.assertEqual(self.data()["tasks"][0]["attempt"],1)

    def test_revoked_upstream_approval_blocks_downstream_work(self):
        self.gate()
        task_id=self.data()["tasks"][0]["id"]
        gate=self.cmd("requestApproval",task=task_id,actor="Lead",title="Scope",category="Requirements")
        self.cmd("decision",id=gate,decision="Approve",actor="Owner",evidence="Confirmed scope")
        self.submit()
        self.task("accept","Reviewer",evidence="Validated")
        other=self.data()["tasks"][1]
        self.assertEqual(other["status"],"Ready")
        self.cmd("decision",id=gate,decision="Request revision",actor="Owner",evidence="Scope changed")
        with self.assertRaisesRegex(ValueError,"approval"):
            self.cmd("task",task=other["id"],actor="Researcher",action="start")

    def test_mcp_task_call_receipt_is_idempotent(self):
        _,endpoint=self.server(Fixture)
        http,studio_url=self.server(Handler)
        self.gate()
        self.task("start")
        task=self.data()["tasks"][0]
        name=task["resources"][0]
        cfg={"providers":{},"mcp":{name:{"url":endpoint,"allowed_tools":["scene_info"]}}}
        (self.studio.home/"connections.json").write_text(json.dumps(cfg))
        data={"op":"call","confirmed":True,"project":self.pid,"task":task["id"],"actor":"Fixture operator",
              "connection":name,"tool":"scene_info","arguments":{},"request_id":"same-tool-command"}
        req=urllib.request.Request(studio_url+"/api/command",data=json.dumps(data).encode(),
                 headers={"Content-Type":"application/json","Origin":studio_url,"X-Studio-Token":http.token})
        with urllib.request.urlopen(req) as response:
            self.assertEqual(json.load(response)["result"]["content"][0]["text"],"fixture scene")
        with urllib.request.urlopen(req) as response:
            self.assertEqual(len(json.load(response)["result"]["result_sha256"]),64)
        self.assertEqual(sum(e["type"]=="ToolCallCompleted" for e in self.data()["events"]),1)
