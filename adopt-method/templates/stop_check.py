"""Optional Stop hook: runs a fast check before Claude ends its turn.

Exit code 2 sends Claude back to fix what failed (Claude Code hooks documentation,
"Stop"). Keep CHECK_COMMAND fast (lint or types), not the full suite: it runs at the end
of every turn. It must be green today: on a project with a lint baseline above zero it
would block every turn. After one blocked attempt Claude may stop (stop_hook_active).
If CHECK_COMMAND is not filled in or Python cannot start the shell, exit code 1 shows
the error without blocking; a command the shell cannot find (exit 127) counts as a
failed check and blocks once.
"""
import json
import os
import subprocess
import sys

CHECK_COMMAND = "[fast check command, e.g. npm run lint]"
OUTPUT_TAIL_LINES = 30
TIMEOUT_SECONDS = 120


def main() -> int:
    event = json.load(sys.stdin)
    if event.get("stop_hook_active"):
        return 0
    if CHECK_COMMAND.startswith("["):
        print("Stop check: CHECK_COMMAND is not filled in.", file=sys.stderr)
        return 1
    try:
        result = subprocess.run(
            CHECK_COMMAND,
            shell=True,
            cwd=os.environ.get("CLAUDE_PROJECT_DIR"),
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"Stop check could not run: {error}", file=sys.stderr)
        return 1
    if result.returncode == 0:
        return 0
    output = (result.stdout + result.stderr).splitlines()[-OUTPUT_TAIL_LINES:]
    print(f"Check failed: {CHECK_COMMAND}", file=sys.stderr)
    print("\n".join(output), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
