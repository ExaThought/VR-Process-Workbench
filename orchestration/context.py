"""Assemble the records and source files a specialist needs for a particular assignment."""

from .common import require, strings


def select_context(plan, name):
    spec = plan.assignments.get(name, {})
    selection = spec.get("records", {name: list(rows) for name, rows in plan.context.items()})
    allowed = plan.records.keys() - {"approvals", "tool_capabilities"}
    require(isinstance(selection, dict) and selection.keys() <= allowed, "Unknown task context collection")
    mapped = plan.mapped_requirements.get(name, set())
    if mapped:
        selected = strings(selection.get("requirements", []), "selected requirements", nonempty=False)
        require("records" not in spec or mapped <= set(selected),
                f"Explicit task context for {name} omits requirements mapped to its deliverables")
        selection = {**selection, "requirements": list(dict.fromkeys([*selected, *sorted(mapped)]))}
    records, sources = {}, {}
    for collection, keys in selection.items():
        ids = strings(keys, collection, nonempty=False)
        rows = plan.records[collection]
        require(set(ids) <= rows.keys(), f"Unknown {collection} IDs: {sorted(set(ids) - rows.keys())}")
        records[collection] = {key: rows[key] for key in ids}
        resource = plan.project["resources"][collection]
        if ids and resource["mode"] == "linked":
            sources[collection] = resource["source"]
    files = {ref["path"]: ref for ref in plan.inputs}
    paths = strings(spec.get("inputs", list(files)), "task input paths", nonempty=False)
    require(set(paths) <= files.keys(), "Task input is outside the work order")
    config = plan.project["configuration"]
    fields = strings(spec.get("configuration_fields", [key for key in
                     ("targets", "input_mode", "offline_required", "visitor_posture", "constraints") if key in config]),
                     "configuration fields", nonempty=False)
    require(set(fields) <= config.keys(), "Unknown task configuration field")
    return {"project_context": records, "linked_sources": sources, "source_files": [files[path] for path in paths],
            "configuration": {key: config[key] for key in fields}}
