#!/usr/bin/env python3
"""Claude-Code-Hook (PostToolUse): lintet/formatiert eine Python-Datei sofort nach
jedem Edit/Write, statt Probleme bis zum Stop-Hook oder zur CI liegen zu lassen.

Verhalten:
- Nicht-Python-Dateien: nichts tun (exit 0).
- ruff format + ruff check --fix auf die betroffene Datei anwenden.
- Bleiben nach dem Autofix Lint-Fehler übrig: exit 2 (blockierend) — Claude Code
  zeigt stderr dem Agenten, der die Datei direkt nachbessert statt erst am Ende.

Liest das Hook-Event als JSON von stdin (siehe Claude-Code-Hooks-Doku).
"""

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def find_venv_tool(name: str) -> str:
    for candidate in (
        REPO_ROOT / ".venv" / "Scripts" / f"{name}.exe",  # Windows
        REPO_ROOT / ".venv" / "bin" / name,  # Linux/Mac
    ):
        if candidate.exists():
            return str(candidate)
    return name  # Fallback: aus PATH auflösen


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0

    file_path = event.get("tool_input", {}).get("file_path")
    if not file_path or not file_path.endswith(".py"):
        return 0

    path = Path(file_path)
    if not path.is_file():
        return 0

    ruff = find_venv_tool("ruff")

    # S603: fester, per find_venv_tool() aufgelöster Pfad zu ruff — kein Nutzer-Input.
    subprocess.run([ruff, "format", str(path)], cwd=REPO_ROOT, capture_output=True)  # noqa: S603
    fix = subprocess.run(  # noqa: S603
        [ruff, "check", "--fix", str(path)], cwd=REPO_ROOT, capture_output=True, text=True
    )
    if fix.returncode == 0:
        return 0

    # Nach Autofix bleiben Probleme übrig, die manuelles Eingreifen brauchen.
    sys.stderr.write(f"ruff check meldet nach Autofix noch Probleme in {path}:\n")
    sys.stderr.write(fix.stdout)
    sys.stderr.write(fix.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
