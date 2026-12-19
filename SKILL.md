---
name: skill-forge-ai
description: Starlake meta-skill studio to design, scaffold, 5-pass audit, version-backup, compare, and generate Nano Banana visual prompt packs for AI agent skills across Claude Code, Gemini CLI, Cursor, Windsurf, Codex & Termux.
---

# skill-forge-ai (by Starlake)

Use this skill to design, build, research (Google / YouTube / GitHub), audit **5 times**, back up, compare, and package high-craft AI agent skills.

## Mode 1 — Local / CLI / Termux
1. **Launch Forge Studio UI** (`http://127.0.0.1:8799`):
   `python3 scripts/forge_studio.py`
2. **Forge a new skill** (scaffolds all agent rules + `VISUAL_PROMPTS.md` + 5-pass audit + ZIP backup snapshot):
   `python3 scripts/skill_forge.py create my-skill --description "What it does"`
3. **Run the 5-Pass Automated Audit** (score out of 100):
   `python3 scripts/skill_forge.py audit ./my-skill`
   - Pass 1: Structure & YAML Frontmatter
   - Pass 2: Python AST & JSON Syntax
   - Pass 3: Secret & Security Scan
   - Pass 4: Local Link & Asset Integrity
   - Pass 5: Token Efficiency & Cloud Fallback
4. **Compare two skill versions**:
   `python3 scripts/skill_forge.py compare ./my-skill-v1 ./my-skill-v2`
5. **Create a backup snapshot**:
   `python3 scripts/skill_forge.py backup ./my-skill`

## Mode 2 — Cloud Chat Fallback (Gemini / ChatGPT Web)
When shell execution is unavailable:
- Research best practices via **Google / YouTube / GitHub search** before designing the skill.
- Generate clean `SKILL.md` + `AGENTS.md` + `README.md` + **Nano Banana visual prompts** (`VISUAL_PROMPTS.md`) directly in chat.
- Run a **manual 5-pass review** (structure, syntax, secrets, links, token budget) before delivering.
