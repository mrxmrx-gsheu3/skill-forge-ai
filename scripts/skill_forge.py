#!/usr/bin/env python3
"""
skill_forge.py — Starlake Meta-Skill Builder, 5-Pass Automated Auditor,
Version Backup Snapshots, Version Comparator & Nano Banana Visual Prompt Generator.
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import ast
import datetime as dt
import json
import re
import zipfile
from pathlib import Path
from typing import Any

FORGE_HOME = Path.home() / ".skill-forge"
SKILLS_DIR = FORGE_HOME / "skills"
BACKUPS_DIR = FORGE_HOME / "backups"
SAFE_NAME = re.compile(r"^[a-z0-9][a-z0-9-]{1,40}$")

SECRET_RE = re.compile(
    r"(?:\bsk-[A-Za-z0-9_\-]{16,}\b|\bgsk_[A-Za-z0-9_\-]{16,}\b|\bAIza[0-9A-Za-z_\-]{25,}\b|"
    r"\bgh[pousr]_[A-Za-z0-9]{20,}\b|\bAKIA[0-9A-Z]{16}\b)"
)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\((\./[^)#?\s]+)\)")


def now_stamp() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")


def ensure_dirs() -> None:
    SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    BACKUPS_DIR.mkdir(parents=True, exist_ok=True)


def validate_name(name: str) -> str:
    n = name.strip().lower()
    if not SAFE_NAME.match(n):
        raise ValueError("Skill name must be lowercase letters, numbers, and '-' (2-41 chars).")
    return n


def generate_visual_prompts(name: str, description: str, author: str = "Starlake") -> str:
    return f"""# Nano Banana / Visual Prompt Pack — `{name}`

Copy and paste any prompt below into **Gemini (Nano Banana / Imagen)** to generate matching ultra-luxury dark-mode assets, then save them inside `./assets/`.

## 1) Hero Banner (`assets/banner.jpg` — 16:9)
```text
Ultra-sleek dark mode GitHub repository hero banner on pure obsidian black background (#09090B) with glowing molten gold (#F59E0B) and electric cyan (#06B6D4) geometric prism emblem. Crisp centered white modern sans-serif typography reading '{name}' with subtitle 'By {author} · {description[:90]}' and sleek pill badges 'ZERO ERRORS' '5-PASS AUDITED' 'MIT LICENSE'. Studio product lighting, razor sharp, high contrast, zero watermarks.
```

## 2) Architecture Pipeline (`assets/architecture.jpg` — 16:9)
```text
Modern dark mode technical system architecture diagram on obsidian slate background (#0A0A0E). Clean glowing gold and cyan connected boxes showing input, core engine for '{name}', automated validation gate, and outputs for Claude Code, Gemini CLI, Cursor, Codex, and Termux. Crisp minimal vector icons, readable labels, luxury developer docs aesthetic.
```

## 3) Live UI / Terminal Preview (`assets/preview.jpg` — 16:9)
```text
Sleek dark mode developer studio UI mockup on matte charcoal (#0B0C12) showcasing '{name}' running cleanly with glowing accent border, green PASS verification checkmarks, and sharp monospace typography. High contrast, minimal luxury SaaS aesthetic.
```
"""


def forge_skill(name: str, description: str, author: str = "Starlake", out_root: Path | None = None) -> dict[str, Any]:
    ensure_dirs()
    sname = validate_name(name)
    desc = description.strip() or f"Production-ready AI agent skill for {sname}."
    root = (out_root or SKILLS_DIR) / sname
    (root / "assets").mkdir(parents=True, exist_ok=True)
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    (root / ".cursor" / "rules").mkdir(parents=True, exist_ok=True)
    (root / ".windsurf" / "rules").mkdir(parents=True, exist_ok=True)
    (root / ".github").mkdir(parents=True, exist_ok=True)

    (root / "SKILL.md").write_text(
        f"""---
name: {sname}
description: {desc}
---

# {sname}

{desc}

## Operating Modes

### Mode 1 — Local / CLI / Termux
1. Run scripts directly inside `scripts/` using Python 3.
2. Verify syntax, secrets, and links before publishing.

### Mode 2 — Cloud Chat Fallback (Gemini / ChatGPT Web)
If shell execution is unavailable:
- Be honest about sandbox limits; do not claim to execute local shell commands.
- Use built-in Google/YouTube/web search tools when up-to-date verification is needed.
- Deliver clean, copy-paste-ready outputs directly in chat.
""",
        encoding="utf-8",
    )
    (root / "AGENTS.md").write_text(
        f"# AGENTS.md — {sname}\n\n- Follow `SKILL.md` for both Mode 1 (local) and Mode 2 (cloud fallback).\n- Never commit API keys or `.env` files.\n",
        encoding="utf-8",
    )
    (root / "CHAT_PROMPT.txt").write_text(
        f"You are running the `{sname}` skill by {author}.\nGoal: {desc}\nAlways verify facts using web/YouTube search when needed, redact secrets, and answer concisely.\n",
        encoding="utf-8",
    )
    (root / ".cursor" / "rules" / f"{sname}.mdc").write_text(
        f"---\ndescription: {desc}\nglobs: \"**/*\"\nalwaysApply: false\n---\n\n# {sname}\nFollow `SKILL.md`.\n",
        encoding="utf-8",
    )
    (root / ".windsurf" / "rules" / f"{sname}.md").write_text(
        f"# Windsurf Rule — {sname}\nFollow `SKILL.md`.\n",
        encoding="utf-8",
    )
    (root / ".github" / "copilot-instructions.md").write_text(
        f"# Copilot Instructions — {sname}\nFollow `SKILL.md`.\n",
        encoding="utf-8",
    )
    (root / "README.md").write_text(
        f"# {sname}\n\n{desc}\n\n[English](./README.md) · [العربية](./README.ar.md) · [Visual Prompts](./VISUAL_PROMPTS.md) · [License](./LICENSE)\n\n## Install\n```bash\nnpx skills add mrxmrx-gsheu3/{sname}\n```\n\n<sub>© 2026 {author} · MIT License</sub>\n",
        encoding="utf-8",
    )
    (root / "README.ar.md").write_text(
        f"<div dir=\"rtl\">\n\n# {sname}\n\n{desc}\n\n© 2026 {author} · رخصة MIT\n\n</div>\n",
        encoding="utf-8",
    )
    (root / "LICENSE").write_text(
        f"MIT License\n\nCopyright (c) 2026 {author}\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software.\n",
        encoding="utf-8",
    )
    (root / ".gitignore").write_text(".env\n__pycache__/\n*.pyc\n.DS_Store\n", encoding="utf-8")
    (root / "VISUAL_PROMPTS.md").write_text(generate_visual_prompts(sname, desc, author), encoding="utf-8")

    audit = audit_skill(root)
    backup = backup_skill(root)
    return {"name": sname, "path": str(root), "audit": audit, "backup": backup}


def audit_skill(skill_dir: Path | str) -> dict[str, Any]:
    """Run the 5-Pass Automated Audit and compute a real score out of 100."""
    root = Path(skill_dir).resolve()
    if not root.exists():
        raise FileNotFoundError(f"Directory not found: {root}")

    passes: list[dict[str, Any]] = []

    # Pass 1: Structure & YAML Frontmatter
    required = ["SKILL.md", "AGENTS.md", "README.md", "LICENSE"]
    missing = [f for f in required if not (root / f).exists()]
    skill_text = (root / "SKILL.md").read_text(encoding="utf-8", errors="replace") if (root / "SKILL.md").exists() else ""
    has_yaml = skill_text.startswith("---") and "name:" in skill_text[:400] and "description:" in skill_text[:600]
    p1_ok = not missing and has_yaml
    passes.append({
        "pass": 1,
        "name": "Structure & YAML Frontmatter",
        "ok": p1_ok,
        "points": 20 if p1_ok else 0,
        "detail": "All required files & YAML valid" if p1_ok else f"Missing: {missing}, YAML ok: {has_yaml}",
    })

    # Pass 2: Python AST & JSON Syntax
    syntax_errs = []
    for py in root.rglob("*.py"):
        try:
            ast.parse(py.read_text(encoding="utf-8", errors="replace"), filename=str(py))
        except SyntaxError as e:
            syntax_errs.append(f"{py.name}:{e.lineno}")
    for jf in root.rglob("*.json"):
        try:
            json.loads(jf.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            syntax_errs.append(jf.name)
    p2_ok = not syntax_errs
    passes.append({
        "pass": 2,
        "name": "Python & JSON Syntax",
        "ok": p2_ok,
        "points": 20 if p2_ok else 0,
        "detail": "Zero syntax errors" if p2_ok else f"Errors: {', '.join(syntax_errs)}",
    })

    # Pass 3: Secret & Security Scan
    leaks = []
    for f in root.rglob("*"):
        if not f.is_file() or f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".zip", ".gif"}:
            continue
        if f.stat().st_size > 512_000:
            continue
        txt = f.read_text(encoding="utf-8", errors="replace")
        if SECRET_RE.search(txt):
            leaks.append(f.relative_to(root).as_posix())
    p3_ok = not leaks
    passes.append({
        "pass": 3,
        "name": "Secret & Security Scan",
        "ok": p3_ok,
        "points": 20 if p3_ok else 0,
        "detail": "No leaked API keys/tokens found" if p3_ok else f"Potential secrets in: {', '.join(leaks)}",
    })

    # Pass 4: Relative Link Integrity
    broken = []
    for md in root.glob("*.md"):
        txt = md.read_text(encoding="utf-8", errors="replace")
        for match in MD_LINK_RE.findall(txt):
            target = (root / match).resolve()
            if not target.exists():
                broken.append(f"{md.name}->{match}")
    p4_ok = not broken
    passes.append({
        "pass": 4,
        "name": "Link & Asset Integrity",
        "ok": p4_ok,
        "points": 20 if p4_ok else 0,
        "detail": "All local links resolved" if p4_ok else f"Broken: {', '.join(broken[:6])}",
    })

    # Pass 5: Token Efficiency & Cloud Fallback
    est_tokens = max(1, len(skill_text) // 4)
    has_fallback = "fallback" in skill_text.lower() or "mode 2" in skill_text.lower()
    p5_ok = est_tokens <= 2500 and has_fallback
    passes.append({
        "pass": 5,
        "name": "Token Efficiency & Fallback",
        "ok": p5_ok,
        "points": 20 if p5_ok else (10 if est_tokens <= 2500 or has_fallback else 0),
        "detail": f"SKILL.md ~{est_tokens} tokens | Cloud Fallback: {'YES' if has_fallback else 'NO'}",
    })

    score = sum(p["points"] for p in passes)
    return {
        "skill": root.name,
        "score": score,
        "verdict": "SHIP READY" if score == 100 else ("GOOD" if score >= 80 else "NEEDS FIXES"),
        "passes": passes,
    }


def backup_skill(skill_dir: Path | str) -> str:
    ensure_dirs()
    root = Path(skill_dir).resolve()
    out_zip = BACKUPS_DIR / f"{root.name}-{now_stamp()}.zip"
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(root.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and not f.name.endswith(".pyc"):
                zf.write(f, f"{root.name}/{f.relative_to(root).as_posix()}")
    return str(out_zip)


def list_backups() -> list[dict[str, Any]]:
    ensure_dirs()
    items = []
    for z in sorted(BACKUPS_DIR.glob("*.zip"), reverse=True):
        items.append({"file": z.name, "size_kb": round(z.stat().st_size / 1024, 1)})
    return items


def compare_skills(dir_a: Path | str, dir_b: Path | str) -> dict[str, Any]:
    a = audit_skill(dir_a)
    b = audit_skill(dir_b)
    winner = a["skill"] if a["score"] > b["score"] else (b["skill"] if b["score"] > a["score"] else "TIE")
    return {"a": a, "b": b, "winner": winner, "delta": b["score"] - a["score"]}


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-forge-ai (by Starlake) — Build, 5-Pass Audit & Backup Skills")
    sub = parser.add_subparsers(dest="cmd")

    p_new = sub.add_parser("create", help="Forge a complete new skill + 5-pass audit + backup snapshot")
    p_new.add_argument("name")
    p_new.add_argument("--description", default="AI agent skill built with Starlake skill-forge-ai.")
    p_new.add_argument("--author", default="Starlake")

    p_aud = sub.add_parser("audit", help="Run the 5-Pass Audit on any skill folder")
    p_aud.add_argument("path")

    p_bak = sub.add_parser("backup", help="Create a timestamped ZIP snapshot backup")
    p_bak.add_argument("path")

    p_cmp = sub.add_parser("compare", help="Compare two skill folders and pick the better one")
    p_cmp.add_argument("path_a")
    p_cmp.add_argument("path_b")

    sub.add_parser("backups", help="List saved snapshot backups")

    args = parser.parse_args()
    if args.cmd == "create":
        print(json.dumps(forge_skill(args.name, args.description, args.author), indent=2, ensure_ascii=False))
    elif args.cmd == "audit":
        print(json.dumps(audit_skill(args.path), indent=2, ensure_ascii=False))
    elif args.cmd == "backup":
        print(json.dumps({"backup": backup_skill(args.path)}, indent=2))
    elif args.cmd == "compare":
        print(json.dumps(compare_skills(args.path_a, args.path_b), indent=2, ensure_ascii=False))
    elif args.cmd == "backups":
        print(json.dumps(list_backups(), indent=2))
    else:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
