# repo-security-review

A skill for auditing GitHub repositories before installing them. Reviews install scripts, source code, and dependencies for data exfiltration, malicious code, or suspicious behavior, then returns a clear verdict (Safe / Caution / Unsafe) with a recommendation.

Works with any AI coding agent that supports skills — Claude Code, Codex, OpenCode, Cursor, and 30+ others via [Skillfish](https://skill.fish).

## Install

```bash
npx skillfish add TheGrowthShortcut-AI-Builders/repo-security-review
```

Skillfish auto-detects your tool (Claude Code, Codex, OpenCode, etc.) and installs to the right location.

### Native Claude Code install

If you'd rather skip Skillfish and just drop the files in directly:

```bash
git clone https://github.com/TheGrowthShortcut-AI-Builders/repo-security-review.git ~/.claude/skills/repo-security-review
```

## Usage

Once installed, just ask your agent things like:

- "Is this repo safe to install? https://github.com/some/repo"
- "Review this install script before I run it"
- "Audit this dependency tree for anything sketchy"

The skill triggers automatically on phrases like *"is this safe"*, *"check this repo"*, *"audit this code"*, *"is this sketchy"*.

## What it checks

- **Install scripts** — `curl | bash` from unknown hosts, eval of remote code, env var harvesting, shell-profile injection
- **Source code** — base64 payloads, reads of `~/.ssh` / `~/.aws` / browser data, obfuscated logic, phone-home behavior
- **Dependencies** — analytics/telemetry packages, typosquatting, suspicious postinstall hooks, GitHub-URL deps instead of registry

See [`references/red-flags.md`](references/red-flags.md) for the full pattern catalog.

## Output

```
## Security Review Summary: [Project]

### ✅ Install Script - CLEAN
### ⚠️ Application Code - SUSPICIOUS
### ✅ Dependencies - CLEAN

### Assessment
[Verdict + recommendation]
```
