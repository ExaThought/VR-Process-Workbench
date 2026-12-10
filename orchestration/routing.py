"""Match requested deliverables to registered specialists."""
from .common import require

def resolve(skills, target):
    if target in skills:
        return target
    for name, row in skills.items():
        if row["skill_id"] == target:
            return name
    matches = [name for name, row in skills.items() if target in row["outputs"]]
    require(len(matches) == 1, f"Target '{target}' needs an exact skill name; matching skills: {matches}")
    return matches[0]
