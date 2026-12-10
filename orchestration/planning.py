"""Resolve production work against the shared registries. Planning is read-only."""

from . import dependencies, executor, routing
from .context import select_context
from .common import BUILD, QA, RELEASE, RELEASE_ROLES, ROOT, artifact, digest, knowledge_path, registry, require, strings
from .approvals import owner_approved


class Plan:
    def __init__(self, knowledge, brief):
        self.knowledge = knowledge_path(knowledge)
        self.folder = self.knowledge.parent.parent
        self.project = registry.read_json(self.knowledge)
        require(self.project["project_id"] and self.project["review_status"] != "template", "Select a real project")
        catalog = registry.read_json(registry.REGISTRY / "skills.json")
        tools = registry.read_json(registry.REGISTRY / "tool-capabilities.json")
        self.tools = registry.validate_registry(catalog, tools)
        self.records = registry.project_records(self.project)
        registry.validate_project(self.project, self.tools, self.records)
        self.skills = registry.index(catalog["skills"], "name", "skill")
        self.stages = {s["stage"]: s["title"] for s in catalog["stages"]}
        self.brief = brief
        require(not brief.keys() - {"project_id", "objective", "targets", "requirement_ids", "decision_ids",
                                    "inputs", "reuse", "acceptance_criteria", "capability_bindings", "assignments",
                                    "requirement_deliverables"}, "Unknown work order field")
        require(brief["project_id"] == self.project["project_id"], "Work order and project IDs differ")
        require(isinstance(brief["objective"], str) and brief["objective"].strip(), "Missing production objective")
        strings(brief["acceptance_criteria"], "acceptance criteria")
        self.context = {}
        for field, collection in (("requirement_ids", "requirements"), ("decision_ids", "decisions")):
            ids = strings(brief.get(field, []), field, False)
            self.context[collection] = {key: self.records[collection][key] for key in ids}
        self.inputs = [artifact(path) for path in strings(brief["inputs"], "input paths")]
        self.reuse = {}
        for name, ref in brief.get("reuse", {}).items():
            require(name in self.skills and set(ref) == {"path", "approval_id"}, f"Invalid equivalent for {name}")
            self.reuse[name] = {**artifact(ref["path"]), "approval_id": ref["approval_id"]}

        self.assignments = brief.get("assignments", {})
        require(isinstance(self.assignments, dict) and self.assignments.keys() <= self.skills.keys(),
                "Assignments must be keyed by registered skill names")
        for name, spec in self.assignments.items():
            require(isinstance(spec, dict) and spec.keys() <= {"objective", "records", "inputs", "configuration_fields",
                    "after", "acceptance_criteria", "approval_gates"}, f"Unknown assignment field for {name}")
            objective = spec.get("objective", brief["objective"])
            require(isinstance(objective, str) and objective.strip(), f"Missing task objective for {name}")
            after = strings(spec.get("after", []), "task prerequisites", False)
            require(set(after) <= self.skills.keys(), f"Unknown task prerequisite for {name}")
            strings(spec.get("acceptance_criteria", []), "task criteria", False)
            gates = spec.get("approval_gates", {})
            require(isinstance(gates, dict) and all(isinstance(k, str) and k.strip() for k in gates)
                    and all(isinstance(v, str) and v.strip() for v in gates.values()), f"Invalid approval gates for {name}")
        mapping = brief.get("requirement_deliverables", {})
        require(isinstance(mapping, dict) and mapping.keys() <= self.records["requirements"].keys(),
                "Unknown requirement in requirement_deliverables")
        self.mapped_requirements = {}
        for rid, labels in mapping.items():
            for label in strings(labels, f"deliverables for {rid}"):
                role = routing.resolve(self.skills, label)
                self.mapped_requirements.setdefault(role, set()).add(rid)
        targets = strings(brief.get("targets", [] if mapping else list(self.assignments)),
                          "target skill names or output labels", nonempty=not mapping)
        self.targets = list(dict.fromkeys(routing.resolve(self.skills, target) for target in targets))
        self.targets.extend(role for role in self.mapped_requirements if role not in self.targets)
        dependencies.resolve_graph(self)
        require(self.assignments.keys() <= self.tasks.keys(), "Assignment outside the selected dependency graph")
        self.task_context = {name: select_context(self, name) for name in self.tasks}
        for name, bindings in brief.get("capability_bindings", {}).items():
            require(name in self.tasks and isinstance(bindings, dict) and
                    bindings.keys() <= set(self.tasks[name]["required_tools"]), f"Invalid capability bindings for {name}")
        self.sources = {c: self.project["resources"][c]["source"] for c, rows in self.context.items()
                        if rows and self.project["resources"][c]["mode"] == "linked"}
        signature = {"contract": 1, "brief": brief, "inputs": self.inputs, "reuse": self.reuse,
                     "context": self.context, "sources": self.sources, "configuration": self.project["configuration"],
                     "roles": {name: {k: row[k] for k in ("version", "content_sha256", "outputs", "dependencies",
                                                           "execution_requirements")} for name, row in self.tasks.items()}}
        if self.assignments or mapping:
            signature["task_context"] = {name: self.task_context[name] for name in self.assignments.keys() | self.mapped_requirements.keys()}
        self.id = "RUN-" + digest(signature)[:24]

    def stage_key(self, name):
        return f"{self.id}/stage-{self.tasks[name]['stage']}"

    def approved(self, key):
        return any(owner_approved(row, key) for row in self.records["approvals"].values())

    def authorizations(self, *keys):
        return {rid: {k: row[k] for k in ("candidate_id", "scope", "approver", "approved_at", "evidence")}
                for rid, row in self.records["approvals"].items()
                if any(owner_approved(row, key) for key in keys)}

    routes = executor.routes
    dependencies = dependencies.dependencies

    def describe(self):
        return {"run_id": self.id, "project_id": self.project["project_id"], "objective": self.brief["objective"],
                "targets": self.targets, "knowledge_revision": self.project["revision"], "equivalents": self.reuse,
                "tasks": [{"skill": name, "id": row["skill_id"], "stage": row["stage"], "stage_name": self.stages[row["stage"]],
                           "version": row["version"], "skill_sha256": row["content_sha256"],
                           "objective": self.assignments.get(name, {}).get("objective", self.brief["objective"]),
                           "requirement_ids": list(self.task_context[name]["project_context"].get("requirements", {})),
                           "decision_ids": list(self.task_context[name]["project_context"].get("decisions", {})),
                           "dependencies": self.dependencies(name), "outputs": row["outputs"], "tools": row["required_tools"],
                           "validation_status": row["validation_status"], "requires_release": name in self.post_release,
                           "stage_authorization": self.stage_key(name)} for name, row in self.tasks.items()]}
