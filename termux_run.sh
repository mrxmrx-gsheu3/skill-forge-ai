#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if ! command -v python3 >/dev/null 2>&1; then
  pkg update -y && pkg install -y python
fi
echo "=== Starlake Skill Forge (Termux) ==="
echo "1) Open Live Forge Studio UI (http://127.0.0.1:8799)"
echo "2) Create a new skill + 5-Pass Audit + Backup"
echo "3) Audit an existing skill folder"
read -r -p "Choose [1-3]: " CHOICE
case "$CHOICE" in
  1) python3 "$ROOT/scripts/forge_studio.py" ;;
  2)
    read -r -p "Skill name (lowercase-with-dashes): " SNAME
    read -r -p "Short description: " SDESC
    python3 "$ROOT/scripts/skill_forge.py" create "$SNAME" --description "$SDESC"
    ;;
  3)
    read -r -p "Path to skill folder: " SPATH
    python3 "$ROOT/scripts/skill_forge.py" audit "$SPATH"
    ;;
  *) echo "Cancelled." ;;
esac
