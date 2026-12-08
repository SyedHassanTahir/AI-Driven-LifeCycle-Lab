import json
import sys
from pathlib import Path


def validate(story_path):
    try:
        story = json.loads(Path(story_path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"BLOCKED: governance file not found: {story_path}")
        return False
    except json.JSONDecodeError as error:
        print(f"BLOCKED: invalid JSON in {story_path}: {error}")
        return False

    errors = []
    if story.get("status") != "READY":
        errors.append("Story is not ready")
    if not story.get("acceptanceCriteria"):
        errors.append("Acceptance criteria missing")
    if not story.get("approvedBy"):
        errors.append("Approval missing")
    if story.get("implementationAllowed") is not True:
        errors.append("Implementation not allowed")

    if errors:
        for error in errors:
            print(f"BLOCKED: {error}")
        return False

    print(f"Story governance validation passed: {story_path}")
    return True


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "governance/story.json"
    sys.exit(0 if validate(path) else 1)
