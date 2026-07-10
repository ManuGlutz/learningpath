#!/usr/bin/env python3
"""Claude-Code-Hook (Stop): harte QS-Gate, bevor der Agent eine Aufgabe als erledigt
meldet. Ersetzt die Erwartung "Agent führt QS aus" durch eine Prüfung, die er nicht
umgehen kann — Ruff-Lint und -Format sind immer Pflicht; pytest/alembic laufen nur,
wenn die Dev-Datenbank erreichbar ist (sonst bleibt die CI die verbindliche Instanz).

Exit 2 blockiert das Stop-Event: Claude Code zeigt stderr dem Agenten, der die
gefundenen Probleme beheben muss, bevor er erneut versucht zu stoppen.
"""

import json
import os
import socket
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parents[2]


def find_venv_tool(name: str) -> str:
    for candidate in (
        REPO_ROOT / ".venv" / "Scripts" / f"{name}.exe",
        REPO_ROOT / ".venv" / "bin" / name,
    ):
        if candidate.exists():
            return str(candidate)
    return name


def find_venv_python() -> str:
    for candidate in (
        REPO_ROOT / ".venv" / "Scripts" / "python.exe",
        REPO_ROOT / ".venv" / "bin" / "python",
    ):
        if candidate.exists():
            return str(candidate)
    return sys.executable


def database_url() -> str:
    # .env enthält die DATABASE_URL für den App-Container (Host "db", nur im
    # Compose-Netz auflösbar) — für einen Check vom Host aus stattdessen dieselbe
    # Konvention wie tests/conftest.py verwenden (Postgres via localhost).
    return os.environ.get("DATABASE_URL", "postgresql://user:password@localhost:5432/appdb")


def db_reachable(timeout: float = 1.0) -> bool:
    url = database_url()
    if not url:
        return False
    parsed = urlparse(url)
    host = parsed.hostname or "localhost"
    port = parsed.port or 5432
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    # S603: cmd besteht immer aus fest aufgelösten Tool-Pfaden dieser Datei — kein
    # Nutzer-Input.
    return subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)  # noqa: S603


def main() -> int:
    try:
        json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        pass

    ruff = find_venv_tool("ruff")
    problems: list[str] = []

    check = run([ruff, "check", "."])
    if check.returncode != 0:
        problems.append("ruff check:\n" + check.stdout + check.stderr)

    fmt = run([ruff, "format", "--check", "."])
    if fmt.returncode != 0:
        problems.append("ruff format --check:\n" + fmt.stdout + fmt.stderr)

    pyright_bin = (
        REPO_ROOT / ".venv" / ("Scripts/pyright.exe" if os.name == "nt" else "bin/pyright")
    )
    if pyright_bin.exists():
        typecheck = run([str(pyright_bin)])
        if typecheck.returncode != 0:
            problems.append("pyright:\n" + typecheck.stdout + typecheck.stderr)

    if db_reachable():
        alembic = find_venv_tool("alembic")
        # Erst auf den aktuellen Stand bringen (idempotent), sonst meldet "check"
        # fälschlich Drift, nur weil die lokale Dev-DB eine neue Migration noch nicht
        # gesehen hat.
        upgrade = run([alembic, "upgrade", "head"])
        if upgrade.returncode != 0:
            problems.append("alembic upgrade head:\n" + upgrade.stdout + upgrade.stderr)
        else:
            check = run([alembic, "check"])
            if check.returncode != 0:
                problems.append("alembic check:\n" + check.stdout + check.stderr)

        py = find_venv_python()
        tests = run([py, "-m", "pytest", "-q"])
        if tests.returncode != 0:
            problems.append("pytest:\n" + tests.stdout[-4000:] + tests.stderr[-2000:])
    else:
        sys.stderr.write(
            "Hinweis: Dev-Datenbank nicht erreichbar (docker compose up -d db) — "
            "pytest/alembic wurden übersprungen, die CI prüft sie verbindlich.\n"
        )

    if problems:
        sys.stderr.write("\n\n".join(problems))
        sys.stderr.write(
            "\n\nQS-Gate fehlgeschlagen — bitte beheben, bevor die Aufgabe als erledigt gilt.\n"
        )
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
