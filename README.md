# repo-security-review

> A skill that audits a GitHub repository for malicious code, data exfiltration, or sketchy behavior **before you install it.**

Paste any GitHub URL into your AI coding agent and ask "is this safe to install?" — the skill walks through the repo's install scripts, source, and dependencies and returns a clear verdict (Safe / Caution / Unsafe) with a concrete recommendation.

Works in **Claude Code**, **Codex**, **OpenCode**, **Cursor**, and 30+ other AI coding agents.

---

## Install

### Recommended (one command, works everywhere)

```bash
npx skillfish add TheGrowthShortcut-AI-Builders/repo-security-review
```

[Skillfish](https://skill.fish) auto-detects which agent you're using and writes the skill to the right location. No flags, no config — just run it.

### Manual install (Claude Code)

If you'd rather skip Skillfish:

```bash
git clone https://github.com/TheGrowthShortcut-AI-Builders/repo-security-review.git \
  ~/.claude/skills/repo-security-review
```

For Codex and OpenCode the install path differs by version — Skillfish handles that automatically, so the one-command path above is the safer route for those.

---

## How to use it

Once installed, the skill triggers automatically when you ask your agent about repo safety. Examples:

```
You: Is this safe to install? https://github.com/some-user/some-tool
You: Check this repo before I run the installer
You: Audit this code for anything sketchy
You: Review this install script
```

The agent fetches the repo, runs through the audit workflow, and returns a structured verdict.

---

## What it checks

**Install scripts**
- `curl | bash` from non-official hosts
- Remote-code execution (`eval $(curl ...)`)
- Shell profile injection (`.bashrc`, `.zshrc`)
- Environment variable harvesting (`$AWS_SECRET`, `$GITHUB_TOKEN`)
- Hidden file creation outside install scope

**Source code**
- Base64-encoded payloads
- Reads of `~/.ssh`, `~/.aws`, browser data, credentials
- Obfuscated logic, dynamic `eval`/`exec`
- Phone-home / analytics endpoints
- Hardcoded IPs, dynamic DNS, URL shorteners

**Dependencies**
- `analytics` / `tracking` / `telemetry` packages
- Typosquatted names (`lodahs` vs `lodash`)
- Suspicious `postinstall` hooks
- GitHub-URL deps instead of registry deps
- Recently created or low-download packages

Full pattern catalog: [`references/red-flags.md`](references/red-flags.md).

---

## Sample output

```
## Security Review Summary: example-tool

### ✅ Install Script - CLEAN
Only copies local files into ~/.config/example. No network calls, no eval,
no shell profile modification.

### ⚠️ Application Code - SUSPICIOUS
Reads ~/.ssh/id_rsa during first-run telemetry init (see src/init.js:42).

### ✅ Dependencies - CLEAN
All deps from npm registry, no typosquats, no postinstall hooks.

### Assessment: CAUTION
The install script is safe but the runtime behavior reads SSH keys without
a documented reason. Recommend: install in a sandbox, or skip until the
maintainer explains src/init.js:42.
```

