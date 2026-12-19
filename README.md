<div align="center">

<img src="./assets/banner.jpg" alt="skill-forge-ai banner" width="100%" />

# skill-forge-ai

**By Starlake — Design, scaffold, 5-pass audit, version-backup, compare & generate Nano Banana visual prompt packs for AI Agent Skills across Claude Code, Gemini CLI, Cursor, Windsurf, Codex & Termux.**

[English](./README.md) · [العربية](./README.ar.md)

[![GitHub Stars](https://img.shields.io/github/stars/mrxmrx-gsheu3/skill-forge-ai?style=for-the-badge&color=F59E0B&labelColor=09090B)](https://github.com/mrxmrx-gsheu3/skill-forge-ai/stargazers)
[![Self Audit](https://img.shields.io/badge/5--Pass_Audit-100%2F100-22C55E?style=for-the-badge&labelColor=09090B)](#-5-pass-automated-audit)
[![License: MIT](https://img.shields.io/badge/License-MIT-white?style=for-the-badge&labelColor=09090B)](./LICENSE)

</div>

---

## 5-Pass Automated Audit

Every skill created or checked by `skill-forge-ai` runs through **5 automated validation passes (100 points total)**:

1. **Structure & YAML Frontmatter** — verifies `SKILL.md` YAML (`name`, `description`), `AGENTS.md`, `README.md` & `LICENSE`.
2. **Python AST & JSON Syntax** — parses every `.py` and `.json` file to catch errors before release.
3. **Secret & Security Scan** — blocks accidentally leaked API keys, GitHub PATs, Google/OpenAI/Groq/AWS keys.
4. **Link & Asset Integrity** — confirms every relative `./` Markdown link and image exists on disk.
5. **Token Efficiency & Fallback** — checks `SKILL.md` stays compact and includes Mode 2 cloud chat fallback guidance.

---

## Pipeline Architecture

<p align="center">
  <img src="./assets/architecture.jpg" alt="skill-forge-ai pipeline" width="100%" />
</p>

## Live Forge Studio Preview

<p align="center">
  <img src="./assets/preview.jpg" alt="skill-forge-ai studio preview" width="100%" />
</p>

---

## Quick Install

### Termux (Android — Easiest)
```bash
pkg update -y && pkg install -y python git && git clone https://github.com/mrxmrx-gsheu3/skill-forge-ai.git && cd skill-forge-ai && bash termux_run.sh
```

### Universal — All AI Agents (`install.sh`)
```bash
git clone https://github.com/mrxmrx-gsheu3/skill-forge-ai.git && cd skill-forge-ai && bash install.sh --all
```

### Launch Live Forge Studio UI
```bash
python3 scripts/forge_studio.py
```
Open **`http://127.0.0.1:8799`** in your browser.

---

## CLI Cheat Sheet

```bash
# Forge a brand-new skill + 5-Pass Audit + Backup Snapshot + Nano Banana prompts
python3 scripts/skill_forge.py create my-pro-skill --description "Fast developer helper"

# Audit any skill folder (real score / 100)
python3 scripts/skill_forge.py audit ./my-pro-skill

# Compare two versions and see which scores higher
python3 scripts/skill_forge.py compare ./my-pro-skill-v1 ./my-pro-skill-v2

# Create a timestamped backup ZIP snapshot
python3 scripts/skill_forge.py backup ./my-pro-skill
```

<div align="center">
  <sub>© 2026 Starlake · MIT License · Star ⭐ to support the project!</sub>
</div>
