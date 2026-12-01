"""Restore the concise AGENTS.md context after an agent compacts."""
import json
from pathlib import Path


def main() -> None:
    instructions = (Path(__file__).resolve().parents[1] / "AGENTS.md").read_text(encoding="utf-8")
    context = instructions.split("## Essential development context\n", 1)[1].split("\n## ", 1)[0].strip()
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": context,
    }}))


if __name__ == "__main__":
    main()
