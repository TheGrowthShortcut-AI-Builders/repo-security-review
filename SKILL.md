---
name: repo-security-review
description: Security audit for GitHub repositories before installation. Use PROACTIVELY whenever the user supplies a GitHub repo URL or asks to download, clone, install, set up, run, or try out any repo/app/tool/package — run the audit FIRST, before any download. Also use when the user wants to check if a repo/app is safe to install, review install scripts for malicious code, verify an open source project isn't collecting data, or audit dependencies for suspicious packages. Triggers on phrases like "download this repo", "clone this", "install this", "set this up", "let's try this repo", "is this safe to install", "check this repo", "review this script", "audit this code", "is this sketchy", or any bare github.com/<owner>/<repo> link.
---

# Repo Security Review

Perform security audits on GitHub repositories to identify data exfiltration, malicious code, or suspicious behavior before installation.

## Workflow

> **Audit before install.** When the user hands you a repo to download/clone/install,
> do NOT run the project's install command first. Clone read-only, audit, and only
> proceed to install/run after presenting the assessment.

### 0. Clone the Repo Locally (read-only)
Download the repo into an isolated temp directory so you can inspect the real files,
not just rendered web pages. Do not execute anything from it yet.
```sh
dest="$(mktemp -d)/repo"
git clone --depth 1 <repo-url> "$dest"
echo "Cloned to: $dest"
```
- If only a website was given, find the underlying `github.com/<owner>/<repo>` URL first.
- Use `--depth 1` to keep it fast; never run install/build steps during the clone.
- Then audit the files on disk (`$dest`) with Read/Grep in the steps below.

### 1. Gather Repository Info
- Read the README to understand what the project does
- Confirm the GitHub repository URL / owner
- Identify install scripts (install.sh, setup.py, Makefile, etc.)

### 2. Review Install Scripts
Fetch and analyze all install scripts for:
- **URLs contacted** - Should only be official sources (GitHub releases, package registries)
- **Commands executed** - Look for curl/wget to unknown hosts, eval of remote code
- **File system access** - Unexpected writes outside install directory
- **Environment variables** - Harvesting of secrets, API keys, credentials

### 3. Audit Source Code
Examine main application code for:
- **Network calls** - All HTTP/HTTPS requests and their destinations
- **Data collection** - Any telemetry, analytics, or phone-home behavior
- **File access** - Reading sensitive files (~/.ssh, ~/.aws, credentials)
- **Obfuscated code** - Base64 encoded strings, eval(), exec()

### 4. Check Dependencies
Review dependency files (package.json, go.mod, requirements.txt, Cargo.toml):
- Look for analytics/telemetry packages
- Check for typosquatted package names
- Verify packages are from reputable sources

### 5. Provide Assessment
Summarize findings with:
- **Overall verdict** (Safe / Caution / Unsafe)
- **Network activity** - All external endpoints contacted
- **Data storage** - Where data is stored (local vs remote)
- **Red flags found** - Any suspicious patterns
- **Recommendation** - Install as-is, build from source, or avoid

## Red Flags Reference

See [references/red-flags.md](references/red-flags.md) for comprehensive list of suspicious patterns.

## Key Suspicious Patterns (Quick Reference)

**Install scripts:**
- `curl | bash` from non-official URLs
- Hidden file creation (dotfiles outside expected locations)
- Modification of shell profiles to inject code
- Download and execute without verification

**Source code:**
- Hardcoded IPs or non-GitHub/official URLs
- Base64 encoded payloads
- Reading SSH keys, AWS credentials, browser data
- Sending data to analytics endpoints
- Obfuscated variable names

**Dependencies:**
- `analytics`, `telemetry`, `tracking` packages
- Misspelled package names (typosquatting)
- Packages with very few downloads/stars
- Dependencies from personal GitHub repos

## Output Format

```
## Security Review Summary: [Project Name]

### [Status Emoji] Install Script - [CLEAN/SUSPICIOUS/DANGEROUS]
[Findings]

### [Status Emoji] Application Code - [CLEAN/SUSPICIOUS/DANGEROUS]
[Findings]

### [Status Emoji] Dependencies - [CLEAN/SUSPICIOUS/DANGEROUS]
[Findings]

### Assessment
[Overall verdict and recommendation]
```

Use checkmarks for clean, warning signs for suspicious, X for dangerous.
