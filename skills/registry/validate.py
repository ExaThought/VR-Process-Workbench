"""Check skill inventory, tool references and shared project knowledge. No mutations."""

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "skills" / "registry"
PROJECT_SCHEMA = ROOT / "projects" / "_knowledge" / "project-knowledge.schema.json"
COLLECTIONS = {
    "requirements", "decisions", "assets", "scenes", "events", "visual_references",
    "performance_budgets", "defects", "approvals", "tool_capabilities",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_path(location):
    relative = PurePosixPath(location)
    require(not relative.is_absolute() and not {"..", ""}.intersection(relative.parts)
            and "\\" not in location and ":" not in location,
            f"Expected a repository-relative POSIX path: {location}")
    candidate = (ROOT / relative).resolve()
    require(candidate.is_relative_to(ROOT) and candidate.is_file(),
            f"Repository file missing or outside workspace: {location}")
    return candidate


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def validate_schema(data, path):
    try:
        from jsonschema import Draft202012Validator, FormatChecker
    except ImportError as error:
        raise ValueError("--schemas requires the jsonschema Python package.") from error
    schema = read_json(path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    error = next(validator.iter_errors(data), None)
    if error:
        location = "/".join(str(value) for value in error.absolute_path)
        raise ValueError(f"{path.name} {location}: {error.message}")


def index(records, field, label):
    result = {}
    for record in records:
        identifier = record[field]
        require(isinstance(identifier, str) and identifier.strip(),
                f"Missing {label} identifier")
        require(identifier not in result, f"Duplicate {label}: {identifier}")
        result[identifier] = record
    return result


def content_fingerprint(folder):
    digest = hashlib.sha256()
    files = sorted(path for path in folder.rglob("*")
                   if path.is_file() and "__pycache__" not in path.parts)
    for path in files:
        content = path.read_bytes()
        try:
            content.decode("utf-8")
        except UnicodeDecodeError:
            pass
        else:
            content = content.replace(b"\r\n", b"\n")
        digest.update(path.relative_to(folder).as_posix().encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(content).digest())
    return digest.hexdigest()


def order_check(skills):
    visiting = set()
    visited = set()

    def visit(name):
        require(name not in visiting, f"Dependency cycle at {name}")
        if name in visited:
            return
        visiting.add(name)
        for dependency in skills[name]["dependencies"]:
            require(dependency in skills, f"{name} references missing dependency {dependency}")
            visit(dependency)
        visiting.remove(name)
        visited.add(name)

    for name in skills:
        visit(name)


def validate_registry(registry, tool_data):
    skills = index(registry["skills"], "name", "skill name")
    for field in ("skill_id", "roadmap_position"):
        values = [item[field] for item in skills.values()]
        require(len(set(values)) == len(values), f"Duplicate {field}")
    names = {
        path.parent.name for path in (ROOT / "skills" / "production").glob("*/SKILL.md")
    }
    require(names == skills.keys(), f"Skill inventory drift: {sorted(names ^ skills.keys())}")
    counts = Counter(record["stage"] for record in skills.values())
    stage_counts = {stage["stage"]: stage["skill_count"] for stage in registry["stages"]}
    require(len(stage_counts) == len(registry["stages"]) and counts == stage_counts,
            "Stage count mismatch or duplicate stage")

    tools = index(tool_data["tools"], "name", "tool name")
    order_check(skills)
    for name, record in skills.items():
        entry = local_path(record["skill_path"])
        expected = ROOT / "skills" / "production" / name / "SKILL.md"
        require(entry == expected.resolve(), f"Wrong entrypoint path for {name}")
        header = entry.read_text(encoding="utf-8").split("---", 2)[1]
        require(re.search(rf"^name: {re.escape(name)}\s*$", header, re.MULTILINE),
                f"Entrypoint name does not match {name}")
        require(record["content_sha256"] == content_fingerprint(entry.parent),
                f"Skill content drift: {name}. Review the version and refresh the fingerprint.")
        for path in record["output_schemas"]:
            require(local_path(path).is_relative_to(entry.parent), f"{name} references a foreign schema")

        route = record["execution_requirements"]["capabilities"]
        primary = {choice["primary"] for choice in route}
        require(primary == set(record["required_tools"]), f"Primary tool mismatch for {name}")
        for choice in route:
            for tool in [choice["primary"], *choice["alternatives"]]:
                require(tool in tools, f"{name} references unknown tool {tool}")
        validation = record["validation"]
        if record["validation_status"] == "BEHAVIOR_TESTED":
            require(validation["behavioral_scope"], f"Missing behavioral test scope for {name}")
        if record["validation_status"] == "PRODUCTION_TESTED":
            require(validation["production_status"] == "PASS",
                    f"Missing production pass for {name}")
    return tools


def resolve_pointer(data, pointer):
    require(pointer.startswith("/"), f"Expected an absolute JSON Pointer: {pointer}")
    for token in pointer[1:].split("/"):
        require(not re.search(r"~(?:[^01]|$)", token), f"Invalid JSON Pointer: {pointer}")
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(data, list):
            require(re.fullmatch(r"0|[1-9][0-9]*", key), f"Invalid array index in {pointer}")
            data = data[int(key)]
        else:
            data = data[key]
    return data


def project_records(project):
    records = {}
    source_cache = {}
    resources = project["resources"]
    require(set(resources) == COLLECTIONS, "Incomplete or unknown project resources")
    for name, resource in resources.items():
        if resource["mode"] == "linked":
            source = resource["source"]
            path = local_path(source["path"])
            if path not in source_cache:
                source_cache[path] = read_json(path)
            document = source_cache[path]
            revision = resolve_pointer(document, source["revision_pointer"])
            require(revision == source["revision"], f"Review changed source revision for {name}")
            source_project = document.get("metadata", {}).get("project_id") or document.get("project_id")
            require(source_project == project["project_id"], f"Wrong project in linked source for {name}")
            rows = resolve_pointer(document, source["pointer"])
            identifier = source["id_field"]
        else:
            require(resource["mode"] == "inline", f"Unknown resource mode for {name}")
            rows, identifier = resource["records"], "id"
        require(isinstance(rows, list), f"{name} must resolve to an array")
        records[name] = index(rows, identifier, name)
    return records


def validate_project(project, tools, records=None):
    if records is None:
        records = project_records(project)
    resources = project["resources"]
    def validate_evidence(items):
        for evidence in items:
            if not evidence["path"].startswith("https://"):
                local_path(evidence["path"])

    config = project["configuration"]
    validate_evidence(config["evidence"])
    for target in config["targets"]:
        validate_evidence(target["evidence"])
    for name, resource in resources.items():
        if resource["mode"] == "linked":
            continue
        for row_id, row in records[name].items():
            validate_evidence(row["evidence"])
            for link in row["links"]:
                require(link["id"] in records[link["collection"]],
                        f"{row_id} references missing {link['collection']} ID {link['id']}")
            if name == "tool_capabilities":
                require(row["tool"] in tools, f"Unknown capability tool: {row['tool']}")
            if name == "approvals" and row["status"] == "approved":
                require(all(row.get(key) for key in ("approver", "candidate_id", "approved_at", "evidence")),
                        f"{row_id} has no complete approval evidence")
            if name == "decisions" and row["status"] == "approved":
                approval = records["approvals"].get(row["approval_id"])
                require(approval and approval["status"] == "approved",
                        f"{row_id} lacks an approved decision authorization")
            if name == "performance_budgets" and row["scene_id"] is not None:
                require(row["scene_id"] in records["scenes"], f"Unknown budget scene: {row['scene_id']}")
    return Counter({name: len(rows) for name, rows in records.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projects", nargs="*", type=Path, help="Project knowledge JSON paths")
    parser.add_argument("--schemas", action="store_true", help="Also run JSON Schema validation using jsonschema")
    args = parser.parse_args()
    try:
        registry = read_json(REGISTRY / "skills.json")
        tools = read_json(REGISTRY / "tool-capabilities.json")
        if args.schemas:
            validate_schema(registry, REGISTRY / "skills.schema.json")
            validate_schema(tools, REGISTRY / "tool-capabilities.schema.json")
        tool_index = validate_registry(registry, tools)
        print(f"Validated {len(registry['skills'])} skills and {len(tool_index)} capabilities.")
        projects = args.projects or sorted((ROOT / "projects").glob("*/knowledge/project-knowledge.json"))
        for path in projects:
            project = read_json(path)
            if args.schemas:
                validate_schema(project, PROJECT_SCHEMA)
            counts = validate_project(project, tool_index)
            print(f"{project['project_id'] or 'Template'}: {sum(counts.values())} linked or inline records validated.")
    except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
        parser.exit(1, f"Validation failed: {error}\n")


if __name__ == "__main__":
    main()
