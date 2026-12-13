"""
SessionStart hook for the data-analytics plugin.

Tells Claude whether the project has a data context file (DATA_CONTEXT.md),
so it reads the business rules before writing SQL, or suggests creating one
when the user starts working with data. Prints one short line; fail-open.
"""

import json
import os
import sys
from pathlib import Path

CANDIDATES = ("DATA_CONTEXT.md", "docs/DATA_CONTEXT.md", "context/DATA_CONTEXT.md", ".claude/DATA_CONTEXT.md")


def main() -> None:
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or json.load(sys.stdin).get("cwd") or ".")
    found = next((project / c for c in CANDIDATES if (project / c).is_file()), None)
    if found:
        msg = (f"data-analytics plugin: data context found at {found.relative_to(project)}. "
               "Read it before writing SQL or computing metrics, and use its metric definitions and gotchas.")
    else:
        msg = ("data-analytics plugin: no DATA_CONTEXT.md in this project. If the user starts querying a "
               "warehouse or dataset, offer the data-context-setup skill once so table rules and metric "
               "definitions are captured.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
