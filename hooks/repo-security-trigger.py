#!/usr/bin/env python3
"""UserPromptSubmit hook: force the repo-security-review skill to run whenever the
user supplies a GitHub repo URL or asks to download/clone/install/run a repo.

Reads the hook JSON on stdin. If the prompt looks like a repo-download intent,
prints a system-reminder to stdout (which Claude Code injects into context).
Stays silent otherwise so normal prompts are untouched."""
import json
import re
import sys

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)

prompt = (data.get("prompt") or "")
low = prompt.lower()

# A bare github.com/<owner>/<repo> link, or a git clone URL.
url_hit = re.search(r"github\.com/[\w.-]+/[\w.-]+", low) or re.search(
    r"\bgit\s+clone\b|\.git\b", low
)

# Download / install / set-up intent aimed at a repo/app/tool/package.
verb = re.search(r"\b(download|clone|install|set ?up|run|try (?:out )?|pull|fetch|use)\b", low)
target = re.search(r"\b(repo|repository|app|tool|package|project|library|cli|script|github)\b", low)
intent_hit = bool(verb and target)

if url_hit or intent_hit:
    print(
        "<system-reminder>"
        "The user's prompt references a GitHub repo or a download/clone/install action. "
        "Before downloading, cloning, installing, building, or running anything, you MUST "
        "invoke the `repo-security-review` skill via the Skill tool and complete the security "
        "audit first. Clone read-only into a temp dir, audit install scripts, source, and "
        "dependencies, present the assessment, and only proceed if it is safe. Do not run the "
        "project's install/setup commands before the audit."
        "</system-reminder>"
    )

sys.exit(0)
