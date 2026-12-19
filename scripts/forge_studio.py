#!/usr/bin/env python3
"""
forge_studio.py — Zero-dependency Dark-Mode Web Studio UI for skill-forge-ai.
Default binding: http://127.0.0.1:8799
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import skill_forge as sf  # noqa: E402

UI_FILE = ROOT / "ui" / "forge.html"


class Handler(BaseHTTPRequestHandler):
    def _json(self, obj: object, code: int = 200) -> None:
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length", "0") or 0)
        return json.loads(self.rfile.read(n).decode("utf-8", errors="replace")) if n else {}

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            data = UI_FILE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if self.path == "/api/state":
            sf.ensure_dirs()
            skills = [p.name for p in sorted(sf.SKILLS_DIR.iterdir()) if p.is_dir()]
            self._json({"skills": skills, "backups": sf.list_backups()})
            return
        self._json({"error": "Not found"}, 404)

    def do_POST(self) -> None:
        try:
            body = self._body()
            if self.path == "/api/create":
                res = sf.forge_skill(
                    body.get("name", ""),
                    body.get("description", ""),
                    body.get("author", "Starlake") or "Starlake",
                )
                self._json(res, 201)
                return
            if self.path == "/api/audit":
                target = sf.SKILLS_DIR / body.get("name", "")
                self._json(sf.audit_skill(target))
                return
            self._json({"error": "Not found"}, 404)
        except Exception as e:
            self._json({"error": str(e)}, 400)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> int:
    parser = argparse.ArgumentParser(description="Start Starlake Skill Forge Studio UI")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8799)
    args = parser.parse_args()
    srv = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Starlake Skill Forge Studio running at: http://{args.host}:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Forge Studio.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
