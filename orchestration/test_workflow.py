"""Exercise the actual registry and ledger with disposable, synthetic project evidence."""

import json
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from . import __main__ as cli
from . import executor, workflow as flow
from .planning import BUILD, QA, RELEASE, RELEASE_ROLES, ROOT, Plan, artifact, registry


class ProductionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="orchestration-test-", dir=ROOT / "projects")
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.knowledge = self.base / "knowledge" / "project-knowledge.json"
        self.knowledge.parent.mkdir()
        self.input = self.file("input.txt", "Synthetic project input")
        self.project = registry.read_json(ROOT / "projects/_knowledge/templates/project-knowledge.json")
        self.project.update(project_id="TEST", review_status="active")
        self.project["configuration"].update(title="Synthetic project", evidence=[{"path": self.input, "locator": "all"}])
        self.brief = {"project_id": "TEST", "objective": "Exercise the production gates",
                      "targets": ["Requirements specification"], "inputs": [self.input],
                      "acceptance_criteria": ["Source intent preserved"]}
        self.name = "vr-business-analyst"
        self.save()

    def file(self, name, contents):
        path = self.base / name
        path.write_text(contents if isinstance(contents, str) else json.dumps(contents), encoding="utf-8")
        return path.relative_to(ROOT).as_posix()

    def save(self):
        self.knowledge.write_text(json.dumps(self.project), encoding="utf-8")

    def plan(self):
        return Plan(self.knowledge, self.brief)

    def approve(self, key):
        rows = self.project["resources"]["approvals"]["records"]
        row = {"id": f"APR-{len(rows) + 1}", "title": "Test authorization", "owner": "Product Owner",
               "authority": "Project Owner", "scope": key, "candidate_id": key, "status": "approved",
               "approver": "Fixture Owner", "approved_at": "2026-12-09T00:00:00Z",
               "links": [], "evidence": [{"path": self.input, "locator": "synthetic decision"}]}
        rows.append(row)
        return row["id"]

    def authorize(self, plan):
        for stage in {plan.stage_key(n) for n in plan.tasks}:
            self.approve(stage)
        self.save()
        return self.plan()

    def submit(self, plan, state, name, worker="maker", candidate=None):
        attempt = state["tasks"][name]["attempt"]
        path = self.file(f"{name}-{attempt}.txt", f"synthetic handoff {name} attempt {attempt}")
        outputs = dict.fromkeys(plan.tasks[name]["outputs"], path)
        if name == BUILD:
            outputs["Packaged build candidate"] = candidate
        manifest = self.file(f"{name}-{attempt}-submission.json", {
            "run_id": plan.id, "skill": name, "attempt": attempt, "outputs": outputs, "candidate": candidate})
        return flow.submission(plan, state, name, worker, manifest)

    def report(self, plan, state, name, accept=True):
        task = state["tasks"][name]
        checks = {k: {"result": "pass" if accept else "fail", "observation": "Synthetic observation",
                      "evidence": [next(iter(task["outputs"].values()))["path"]]} for k in flow.checks(plan, name)}
        return self.file(f"{name}-{task['attempt']}-review.json", {
            "submission_sha256": task["manifest"]["sha256"], "verdict": "accept" if accept else "reject",
            "checks": checks, "corrective_action": "Restore the missing source mapping"})

    def test_all_79_and_dependency_order(self):
        self.brief["targets"] = list(self.plan().skills)
        plan = self.plan()
        self.assertEqual(len(plan.tasks), 79)
        seen = set()
        for name in plan.tasks:
            self.assertTrue(set(plan.dependencies(name)) <= seen)
            seen.add(name)

    def test_selective_plan_stage_gate_and_drift(self):
        plan = self.plan()
        self.assertEqual(list(plan.tasks), [self.name])
        with flow.session(plan) as state:
            self.assertFalse(flow.status(plan, state)["ready_to_start"])
            with self.assertRaisesRegex(ValueError, "Owner approval"):
                flow.start(plan, state, self.name, "maker")
        self.assertFalse((self.knowledge.parent / "production-state.sqlite3").exists())
        self.approve("another-run/stage-1")
        self.save()
        plan = self.plan()
        self.assertFalse(plan.approved(plan.stage_key(self.name)))
        old = plan.id
        self.file("input.txt", "Revised scope")
        self.assertNotEqual(old, self.plan().id)

    def test_reject_correct_retest_and_invalidate_dependents(self):
        downstream = "industrial-domain-researcher"
        self.brief["targets"] = [downstream]
        plan = self.authorize(self.plan())
        with flow.session(plan, True) as state:
            with self.assertRaisesRegex(ValueError, "independent acceptance"):
                flow.start(plan, state, downstream, "researcher")
            flow.start(plan, state, self.name, "maker")
            self.submit(plan, state, self.name)
            path = self.report(plan, state, self.name, False)
            with self.assertRaisesRegex(ValueError, "author"):
                flow.review(plan, state, self.name, " MAKER ", path)
            flow.review(plan, state, self.name, "reviewer", path)
            director = flow.coordinate(plan, state)
            self.assertEqual(director["corrections"][0]["previous_worker"], "maker")
            self.assertEqual(director["stage_gates"][0]["status"], "open")
            retry = flow.start(plan, state, self.name, "maker")
            self.assertEqual(retry["attempt"], 2)
            self.assertIn("missing source", retry["correction"]["action"])
            self.submit(plan, state, self.name)
            flow.review(plan, state, self.name, "qa", self.report(plan, state, self.name))
            self.assertEqual(state["tasks"][self.name]["state"], "accepted")
            self.assertIn(self.name, flow.coordinate(plan, state)["stage_gates"][0]["accepted"])
            # Some research roles require further verified tools. Inspect the accepted handoff directly.
            self.assertIn(self.name, flow.packet(plan, state, downstream)["upstream"])
            self.file(f"{self.name}-2.txt", "Modified after review")
            self.assertNotIn(self.name, flow.packet(plan, state, downstream)["upstream"])
            self.assertTrue(any("independent acceptance" in r for r in flow.readiness(plan, state)(downstream)))
            self.assertIn(downstream, flow.reopen(plan, state, self.name, "lead", "Changed document")["invalidated"])
        with flow.session(plan) as state:
            self.assertEqual(state["tasks"][self.name]["state"], "correction")
            self.assertIn("reject", [e["action"] for e in state["history"]])

    def test_equivalent_inputs_and_project_specific_mcp(self):
        self.brief["targets"] = ["SKL-028"]
        name = "unreal-lighting-artist"
        key = self.approve("sha256:" + artifact(self.input)["sha256"])
        self.brief["reuse"] = {n: {"path": self.input, "approval_id": key}
                              for n in ("vr-lighting-art-director", "vr-rendering-specialist")}
        self.save()
        plan = self.authorize(self.plan())
        self.assertEqual(list(plan.tasks), [name])
        self.assertTrue(plan.routes(name)[1])
        self.verify_tool(plan, name, "Unreal MCP")
        self.save()
        plan = self.plan()
        with flow.session(plan) as state:
            packet = flow.start(plan, state, name, "lighting")
            self.assertEqual(packet["execution_routes"][0]["tool"], "Unreal MCP")
            self.assertEqual(len(packet["upstream"]), 2)
        self.file("input.txt", "Revised equivalent")
        plan = self.plan()
        with flow.session(plan) as state:
            self.assertTrue(any("equivalent" in r for r in flow.readiness(plan, state)(name)))

    def verify_tool(self, plan, name, tool):
        rows = self.project["resources"]["tool_capabilities"]["records"]
        rows.append({"id": f"USE-{len(rows) + 1}", "tool": tool, "candidate_id": f"{plan.id}/{name}",
                     "status": "verified_available", "scope": "Synthetic operation", "owner": "Test lead",
                     "links": [], "evidence": [{"path": self.input, "locator": "synthetic preflight"}]})

    def test_atomic_claim_and_dispatch_failure_recovery(self):
        plan = self.authorize(self.plan())
        def claim(worker):
            try:
                with flow.session(plan, True) as state:
                    flow.start(plan, state, self.name, worker)
                return worker
            except ValueError:
                return None
        with ThreadPoolExecutor(2) as pool:
            winners = [w for w in pool.map(claim, ["a", "b"]) if w]
        self.assertEqual(len(winners), 1)
        args = SimpleNamespace(skill=self.name, actor=winners[0], workspace_write=False)
        with patch.object(executor, "codex_worker", side_effect=ValueError("unavailable")):
            with self.assertRaisesRegex(ValueError, "unavailable"):
                cli.dispatch(plan, args)
        with patch.object(executor, "codex_worker", return_value="Synthetic handoff"):
            self.assertEqual(cli.dispatch(plan, args)["state"], "working")
        with flow.session(plan) as state:
            self.assertEqual([e["action"] for e in state["history"]],
                             ["started", "dispatched", "dispatch_failed", "dispatched", "worker_returned"])

    def test_worker_process_contract(self):
        fixture = self.file("stub.py", """import pathlib, sys
args = sys.argv[1:]
assert args[:4] == ['exec', '--ephemeral', '--sandbox', 'read-only']
assert args[-1] == '-' and 'vr-business-analyst' in sys.stdin.read()
pathlib.Path(args[args.index('-o') + 1]).write_text('Fixture handoff', encoding='utf-8')
""")
        run = subprocess.run
        def run_fixture(argv, **kwargs):
            return run([sys.executable, str(ROOT / fixture), *argv[1:]], **kwargs)
        with patch.object(executor.shutil, "which", return_value=sys.executable), patch.object(executor.subprocess, "run", run_fixture):
            self.assertEqual(executor.codex_worker({"skill": self.name}), "Fixture handoff")

    def test_task_context_criteria_and_stage_completion(self):
        other = self.file("other.txt", "Unrelated team material")
        self.brief["inputs"].append(other)
        self.project["resources"]["requirements"]["records"] = [
            {"id": key, "title": title, "links": [], "evidence": []} for key, title in
            (("FR-001", "Assess reach"), ("FR-002", "Test audio"))]
        self.save()
        self.brief["requirement_ids"] = ["FR-001", "FR-002"]
        self.brief["assignments"] = {self.name: {"records": {"requirements": ["FR-001"]},
            "objective": "Verify the reach requirement", "inputs": [self.input], "configuration_fields": ["targets"],
            "acceptance_criteria": ["Reach is measurable"]}}
        del self.brief["targets"]
        plan = self.authorize(self.plan())
        with flow.session(plan, True) as state:
            assignment = flow.start(plan, state, self.name, "maker")
            self.assertEqual(list(assignment["project_context"]["requirements"]), ["FR-001"])
            self.assertEqual(list(assignment["configuration"]), ["targets"])
            self.assertEqual([r["path"] for r in assignment["source_files"]], [self.input])
            self.assertIn("Reach is measurable", assignment["acceptance_checks"])
            self.assertEqual(assignment["objective"], "Verify the reach requirement")
            self.submit(plan, state, self.name)
            self.assertEqual(flow.coordinate(plan, state)["awaiting_review"], [self.name])
            flow.review(plan, state, self.name, "qa", self.report(plan, state, self.name))
            self.assertEqual(flow.coordinate(plan, state)["stage_gates"][0]["status"], "passed")
        self.brief["assignments"][self.name]["records"] = {"requirements": ["FR-INVALID"]}
        with self.assertRaisesRegex(ValueError, "Unknown requirements"):
            self.plan()

    def test_task_specific_human_gate_and_revocation(self):
        name = "industrial-domain-researcher"
        self.brief["targets"] = [name]
        rid = self.approve("design-r2")
        row = self.project["resources"]["approvals"]["records"][0]
        row.update(status="pending", authority="Engineering reviewer", candidate_id=None,
                   approved_at=None, approver=None, evidence=[])
        self.save()
        self.brief["assignments"] = {name: {"approval_gates": {rid: "design-r2"}}}
        plan = self.authorize(self.plan())
        for tool in plan.tasks[name]["required_tools"]:
            if tool != "Workspace files":
                self.verify_tool(plan, name, tool)
        self.save()
        plan = self.plan()
        with flow.session(plan, True) as state:
            overview = flow.coordinate(plan, state)
            self.assertEqual(overview["ready_to_start"], [self.name])
            self.assertEqual(overview["approval_requests"][0]["tasks"], [name])
            flow.start(plan, state, self.name, "maker")
            self.submit(plan, state, self.name)
            flow.review(plan, state, self.name, "qa", self.report(plan, state, self.name))
            with self.assertRaisesRegex(ValueError, rid):
                flow.start(plan, state, name, "research")
        row.update(status="approved", approver="Engineer", approved_at="2026-12-09T00:00:00Z",
                   candidate_id="design-r1", evidence=[{"path": self.input, "locator": "synthetic review"}])
        self.save()
        with flow.session(plan) as state:
            self.assertTrue(flow.coordinate(self.plan(), state)["approval_requests"])
        row["candidate_id"] = "design-r2"
        self.save()
        authorized = self.plan()
        self.assertEqual(plan.id, authorized.id)
        with flow.session(authorized, True) as state:
            flow.start(authorized, state, name, "research")
            self.assertIn(rid, state["history"][-1]["approvals"])
        row["status"] = "pending"
        self.save()
        revoked = self.plan()
        with flow.session(revoked) as state:
            with self.assertRaisesRegex(ValueError, rid):
                flow.clear_to_work(revoked, state, name)

    def test_project_dependency_and_cycle(self):
        market = "vr-market-experience-researcher"
        domain = "industrial-domain-researcher"
        self.brief["targets"] = [market]
        self.brief["assignments"] = {market: {"after": [domain]}}
        plan = self.plan()
        self.assertEqual(list(plan.tasks), [self.name, domain, market])
        self.assertIn(domain, plan.dependencies(market))
        self.brief["assignments"][domain] = {"after": [market]}
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.plan()

    def test_route_deliverables_by_requirement(self):
        del self.brief["targets"]
        self.project["resources"]["requirements"]["records"] = [
            {"id": key, "title": key, "links": [], "evidence": []} for key in ("FR-A", "FR-B")]
        self.save()
        downstream = "industrial-domain-researcher"
        self.brief["requirement_deliverables"] = {
            "FR-A": ["Requirements specification", "Acceptance criteria"], "FR-B": [downstream]}
        with self.assertRaisesRegex(ValueError, "matching skills"):
            self.plan()
        self.brief["requirement_deliverables"]["FR-A"][1] = "SKL-001"
        plan = self.plan()
        self.assertEqual(plan.targets, [self.name, downstream])
        rows = plan.describe()["tasks"]
        self.assertEqual([r["requirement_ids"] for r in rows], [["FR-A"], ["FR-B"]])
        self.brief["assignments"] = {downstream: {"records": {"requirements": ["FR-A"]}}}
        with self.assertRaisesRegex(ValueError, "omits requirements"):
            self.plan()

    def test_end_to_end_release_and_revocation(self):
        deploy = "vr-deployment-specialist"
        self.brief["targets"] = [deploy]
        catalog = self.plan().skills
        deps = {dep for n in RELEASE_ROLES for dep in catalog[n]["dependencies"]} - RELEASE_ROLES
        key = self.approve("sha256:" + artifact(self.input)["sha256"])
        self.brief["reuse"] = {n: {"path": self.input, "approval_id": key} for n in deps}
        self.save()
        plan = self.authorize(self.plan())
        for name, row in plan.tasks.items():
            for tool in row["required_tools"]:
                if tool != "Workspace files":
                    self.verify_tool(plan, name, tool)
        self.save()
        plan = self.plan()
        build = self.file("synthetic-package.bin", "synthetic candidate bytes")
        with flow.session(plan, True) as state:
            for name in plan.tasks:
                if name == deploy:
                    with self.assertRaisesRegex(ValueError, "owner-authorized release"):
                        flow.start(plan, state, name, "operator")
                    continue
                worker = "tester" if name in QA else "maker"
                if name in QA:
                    with self.assertRaisesRegex(ValueError, "independent worker"):
                        flow.start(plan, state, name, "maker")
                flow.start(plan, state, name, worker)
                if name in QA:
                    with self.assertRaisesRegex(ValueError, "Wrong build"):
                        self.submit(plan, state, name, worker, self.input)
                self.submit(plan, state, name, worker, build)
                flow.review(plan, state, name, "independent-reviewer", self.report(plan, state, name))
            issues, gate = flow.release_gate(plan, state)
            self.assertEqual(len(issues), 1)
            self.assertIn("Owner approval", issues[0])
        self.approve(gate)
        self.save()
        plan = self.plan()
        brief_path = self.base / "brief.json"
        brief_path.write_text(json.dumps(self.brief), encoding="utf-8")
        args = cli.parser().parse_args(["--project", str(self.knowledge), "--brief", str(brief_path),
                                        "release", "--actor", "release-manager"])
        self.assertEqual(cli.execute(args)["state"], "released")
        with flow.session(plan) as state:
            self.assertEqual(flow.status(plan, state)["release"]["state"], "released")
            self.assertEqual(flow.start(plan, state, deploy, "operator")["build_candidate"]["path"], build)
            plan.records["defects"]["DEF-01"] = {"severity": "high", "status": "fixed"}
            self.assertTrue(any("DEF-01" in s for s in flow.release_gate(plan, state)[0]))
            plan.records["defects"].clear()
            self.file("synthetic-package.bin", "different build")
            self.assertEqual(flow.status(plan, state)["release"]["state"], "blocked")


if __name__ == "__main__":
    unittest.main()
