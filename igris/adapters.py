"""Opt-in transports. Configuration contains environment variable names, never credentials."""
import json
import os
import shutil
import subprocess
import tempfile
import threading
import queue
import time
from contextlib import contextmanager
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

from .production import transition
from .storage import check, event, now, project, required, save_task, tasks, uid


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise ValueError("Endpoint redirects are disabled")


def request(url, payload=None, headers=None, timeout=45):
    req = urllib.request.Request(url, data=None if payload is None else json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect()).open(req, timeout=timeout) as res:
        raw = res.read(4_194_305)
        check(len(raw) <= 4_194_304, "Adapter response too large")
        if not raw.strip():
            return {}, res.headers
        if "text/event-stream" in res.headers.get("Content-Type", ""):
            messages = [json.loads(line[6:]) for line in raw.decode().splitlines() if line.startswith("data: ")]
            value = next((m for m in messages if "result" in m or "error" in m), {})
        else:
            value = json.loads(raw)
        return value, res.headers


def configuration(studio):
    f = studio.home / "connections.json"
    return json.loads(f.read_text(encoding="utf-8-sig")) if f.exists() else {"providers": {}, "mcp": {}}


def settings(db):
    return {r[0]: json.loads(r[1]) for r in db.execute("SELECT key,value FROM settings")}


def route(cfg, offline):
    kind = cfg.get("kind", "mcp")
    if kind == "codex":
        check(not offline, "Offline mode prevents external Codex dispatch")
        return "", {}
    url = cfg.get("url", "").rstrip("/")
    parsed = urlsplit(url)
    local = parsed.hostname in {"127.0.0.1", "::1"}
    check(parsed.scheme in {"http","https"} and not (parsed.username or parsed.password or parsed.query or parsed.fragment),
          "Configure an HTTP endpoint without credentials in its URL")
    check(local or (not offline and parsed.scheme == "https"), "External endpoints require online mode and HTTPS")
    check(kind not in {"ollama", "lmstudio"} or local, "Local inference needs a numeric loopback endpoint")
    header = {}
    if cfg.get("key_env"):
        key = os.getenv(cfg["key_env"])
        check(key, "Configured credential environment variable is unavailable")
        header["Authorization"] = "Bearer " + key
    return url, header


def providers(cfg):
    return {name: {"kind": row["kind"], "model": row.get("model"), "timeout": row.get("timeout", 90),
                   "max_output": row.get("max_output", 1500)} for name, row in cfg["providers"].items()}


def models(cfg, offline):
    url, headers = route(cfg, offline)
    if cfg["kind"] == "codex":
        return [cfg["model"]] if cfg.get("model") else []
    ollama = cfg["kind"] == "ollama"
    result, _ = request(url + ("/api/tags" if ollama else "/models"), headers=headers)
    return [m["name" if ollama else "id"] for m in result["models" if ollama else "data"]]


def infer(cfg, prompt, offline):
    url, headers = route(cfg, offline)
    timeout = max(1, min(int(cfg.get("timeout", 90)), 600))
    limit = max(1, min(int(cfg.get("max_output", 1500)), 16384))
    kind, model = cfg["kind"], cfg.get("model")
    if kind == "codex":
        binary = shutil.which("codex.exe" if os.name == "nt" else "codex")
        check(binary, "Codex CLI unavailable")
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "handoff.txt"
            cmd = [binary, "exec", "--ephemeral", "--skip-git-repo-check", "--ignore-user-config",
                   "--sandbox", "read-only", "-o", str(out)]
            if model:
                cmd.extend(["-m", model])
            result = subprocess.run([*cmd, "-"], input=prompt, cwd=temp, encoding="utf-8", capture_output=True, timeout=timeout)
            check(result.returncode == 0 and out.is_file(), "Codex returned no handoff")
            return out.read_text(encoding="utf-8"), None
    check(model, "Configure a model before execution")
    messages = [{"role":"user", "content":prompt}]
    if kind == "openai":
        body = {"model":model, "input": prompt, "max_output_tokens":limit, "store":False}
        if cfg.get("reasoning"):
            body["reasoning"] = {"effort": cfg["reasoning"]}
        r, _ = request(url + "/responses", body, headers, timeout)
        result = "\n".join(part["text"] for item in r.get("output", []) if item.get("type") == "message"
                           for part in item.get("content", []) if part.get("type") == "output_text")
        return result, r.get("usage", {}).get("total_tokens")
    if kind == "ollama":
        r, _ = request(url+"/api/chat", {"model":model, "messages":messages, "stream":False,
                         "options":{"num_predict":limit}}, headers, timeout)
        counts = (r.get("prompt_eval_count"), r.get("eval_count"))
        return r["message"]["content"], sum(counts) if all(isinstance(c,int) for c in counts) else None
    check(kind == "lmstudio", "Unknown provider adapter")
    r, _ = request(url+"/chat/completions", {"model":model,"messages":messages,"max_tokens":limit}, headers, timeout)
    return r["choices"][0]["message"]["content"], r.get("usage",{}).get("total_tokens")


def job(studio, pid, tid, actor, name, confirmed):
    cfg = configuration(studio)["providers"][name].copy()
    with studio.connect(True) as db:
        opts = settings(db)
        offline = opts["offline"] or project(db,pid)["info"].get("mode")=="Offline"
        route(cfg, offline)
        check(confirmed is True, "Confirm sending this assignment and its input excerpts to the selected provider")
        t = next((r for r in tasks(db,pid) if r["id"] == tid), None)
        check(t and t["status"] == "Ready", "Assignment is not ready")
        policy = cfg.get("skills", {}).get(t["skill"], {})
        cfg.update({k:v for k,v in policy.items() if k in {"model","max_output","reasoning","timeout","context_chars"}})
        if cfg.get("token_budget") is not None:
            used = db.execute("SELECT meta FROM events WHERE project=? AND type='ProviderReturned'",(pid,)).fetchall()
            consumed = sum(json.loads(r[0]).get("tokens") or 0 for r in used)
            check(consumed + int(cfg.get("max_output",1500)) <= cfg["token_budget"], "Project provider token budget reached")
        transition(db,pid,{"action":"start","actor":actor,"task":tid})
        t = next(r for r in tasks(db,pid) if r["id"] == tid)
        package = db.execute("SELECT definition,files FROM versions WHERE name=? AND version=?",
                             (t["skill"],t["version"])).fetchone()
        limit = max(256,min(100000,int(cfg.get("context_chars",24000))))
        remaining = limit
        excerpts = []
        for aid in t["inputs"]:
            row = db.execute("SELECT name,preview FROM artifacts WHERE project=? AND id=?", (pid,aid)).fetchone()
            if row:
                excerpt = row["preview"][:remaining]
                excerpts.append({"id":aid,"name":row["name"],"text":excerpt,"truncated":len(excerpt)<len(row["preview"])})
                remaining -= len(excerpt)
        files = json.loads(package["files"])
        references = {}
        for path in sorted(files):
            if remaining and isinstance(files,dict) and path.startswith("references/") and path.endswith((".md",".json")):
                text = (studio.blobs/files[path]).read_bytes()[:remaining*4].decode("utf-8-sig",errors="replace")[:remaining]
                references[path] = text
                remaining -= len(text)
        info=project(db,pid)["info"]
        prompt = json.dumps({"role":package["definition"],"project":pid,"task":tid,"objective":t["objective"],
                             "context":{k:info[k] for k in ("engine","engineVersion","device","platform","constraints") if k in info},
                             "outputs":t["required_outputs"],"sources":excerpts,"skill_references":references},ensure_ascii=False)
        t["job"] = uid("JOB")
        save_task(db,t)
        event(db,pid,"ProviderStarted", name,tid,t["skill"],provider=name,model=cfg.get("model"))

    def run():
        try:
            with studio.connect() as db:
                offline = settings(db)["offline"] or project(db,pid)["info"].get("mode")=="Offline"
            result, tokens = infer(cfg,prompt,offline)
            check(result.strip(), "Provider returned an empty handoff")
            with studio.connect(True) as db:
                current = next(row for row in tasks(db,pid) if row["id"]==tid)
                check(current.get("job")==t["job"], "Assignment changed")
                aid = studio.add_file(db,pid,f"{t['skill']}-attempt-{t['attempt']}.md",result.encode(),tid,t["skill"],meta={"dependencies":t["inputs"]})
                current["outputs"].append(aid)
                current.pop("job",None)
                save_task(db,current)
                event(db,pid,"ProviderReturned",name,tid,t["skill"],artifact=aid,tokens=tokens,model=cfg.get("model"))
                transition(db,pid,{"action":"submit","task":tid,"actor":actor})
        except Exception as error:
            with studio.connect(True) as db:
                current = next(row for row in tasks(db,pid) if row["id"]==tid)
                if current.get("job")==t["job"]:
                    current.pop("job",None)
                    save_task(db,current)
                    transition(db,pid,{"action":"fail","task":tid,"actor":actor,"evidence":f"Provider job failed ({type(error).__name__}). Check model, authorization and endpoint."})
    threading.Thread(target=run,daemon=True).start()
    return t["job"]


@contextmanager
def rpc_channel(cfg, offline):
    if cfg.get("transport")=="stdio":
        check(not offline,"External tool processes require connected mode")
        binary=Path(cfg.get("executable",""))
        check(binary.is_absolute() and binary.is_file(),"Configure an absolute MCP executable path")
        args=cfg.get("arguments",[])
        check(isinstance(args,list) and all(isinstance(arg,str) for arg in args),"Invalid MCP process arguments")
        process=subprocess.Popen([str(binary),*args],stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        replies=queue.Queue(maxsize=128)
        def reader():
            try:
                while True:
                    line=process.stdout.readline(4_194_305)
                    if not line or len(line)>4_194_304:
                        break
                    replies.put_nowait(json.loads(line))
            except (ValueError,OSError,queue.Full):
                pass
            finally:
                try:
                    replies.put_nowait(None)
                except queue.Full:
                    pass
        thread=threading.Thread(target=reader,daemon=True)
        thread.start()
        def rpc(name,seq,args):
            msg={"jsonrpc":"2.0","method":name,"params":args}
            if seq is not None:
                msg["id"]=seq
            process.stdin.write((json.dumps(msg)+"\n").encode())
            process.stdin.flush()
            if seq is None:
                return {},{}
            deadline=time.monotonic()+20
            while time.monotonic()<deadline:
                try:
                    reply=replies.get(timeout=max(.01,deadline-time.monotonic()))
                except queue.Empty:
                    break
                check(isinstance(reply,dict),"MCP process closed its output")
                if reply.get("id")==seq:
                    check("error" not in reply,"MCP process rejected the operation")
                    return reply["result"],{}
            raise ValueError("MCP process timed out")
        try:
            yield rpc,{}
        finally:
            process.stdin.close()
            if process.poll() is None:
                process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
            thread.join(timeout=1)
            process.stdout.close()
        return
    url, headers = route(cfg,offline)
    headers["Accept"] = "application/json, text/event-stream"
    def rpc(name, seq, args):
        msg = {"jsonrpc":"2.0","method":name,"params":args}
        if seq is not None:
            msg["id"] = seq
        reply, head = request(url,msg,headers,20)
        check("error" not in reply and (seq is None or reply.get("id")==seq), "MCP request failed or response ID mismatched")
        return reply.get("result",{}), head
    yield rpc,headers


def mcp(cfg, offline, method, params=None):
    with rpc_channel(cfg,offline) as (rpc,headers):
        return mcp_session(rpc,headers,cfg,method,params)


def mcp_session(rpc,headers,cfg,method,params):
    init, head = rpc("initialize",1,{"protocolVersion":"2025-03-26","capabilities":{},
                                    "clientInfo":{"name":"IGRIS","version":"1.0"}})
    check(init.get("protocolVersion"), "Missing MCP negotiation")
    if head.get("Mcp-Session-Id"):
        headers["Mcp-Session-Id"] = head["Mcp-Session-Id"]
    headers["MCP-Protocol-Version"] = init["protocolVersion"]
    rpc("notifications/initialized",None,{})
    tools, cursor = [], None
    for page in range(50):
        listing,_ = rpc("tools/list",2+page,{"cursor":cursor} if cursor else {})
        tools.extend(listing["tools"])
        cursor=listing.get("nextCursor")
        if not cursor:
            break
    if method=="probe":
        return {"tools":[{k:t.get(k) for k in ("name","description","inputSchema")} for t in tools],"last_seen":now()}
    check(params["name"] in cfg.get("allowed_tools",[]) and any(t["name"]==params["name"] for t in tools),
          "Tool is outside the discovered and configured permissions")
    result,_ = rpc("tools/call",100,params)
    check(not result.get("isError"),"MCP operation reported failure")
    return result
