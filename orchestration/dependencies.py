"""Build and order specialist handoffs, including build-before-QA dependencies."""

from .common import BUILD, QA, RELEASE, RELEASE_ROLES, require


def resolve_graph(plan):
    plan.tasks = {}
    used = set()
    def select(name, visiting):
        if name in plan.reuse:
            used.add(name)
            return
        if name in plan.tasks:
            return
        require(name not in visiting, f"Task dependency cycle at {name}")
        for upstream in prerequisites(plan, name):
            select(upstream, visiting | {name})
        plan.tasks[name] = plan.skills[name]

    for name in plan.targets:
        require(name not in plan.reuse, f"A requested target must run: {name}")
        select(name, set())
    require(used == plan.reuse.keys(), "Equivalent artifact supplied outside the selected dependency graph")
    require("vr-deployment-specialist" not in plan.tasks or RELEASE in plan.tasks,
            "Deployment requires the candidate's release gate in this work order")
    plan.post_release = set()
    if RELEASE in plan.tasks:
        require(RELEASE_ROLES <= plan.tasks.keys(), "Release requires candidate-specific build and QA tasks")
        # Restore topological order after adding the candidate-specific build handoff to QA.
        ordered = {}
        def visit(name, stack):
            if name in ordered or name in plan.reuse:
                return
            require(name not in stack, f"Candidate workflow has a dependency cycle at {name}")
            for upstream in plan.dependencies(name):
                visit(upstream, stack | {name})
            ordered[name] = plan.tasks[name]
        for name in plan.tasks:
            visit(name, set())
        plan.tasks = ordered
        for name in plan.tasks:
            if any(dep == RELEASE or dep in plan.post_release for dep in plan.dependencies(name)):
                plan.post_release.add(name)


def prerequisites(plan, name):
    return list(dict.fromkeys([*plan.skills[name]["dependencies"], *plan.assignments.get(name, {}).get("after", [])]))


def dependencies(plan, name):
    deps = prerequisites(plan, name)
    # Device/build qualification must consume a real package when release is in scope.
    if RELEASE in plan.tasks and name in QA and BUILD not in deps:
        deps.append(BUILD)
    return deps
