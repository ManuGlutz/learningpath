# Projekt-Kontext

> Dieses Dokument ist die Basis-Instruktion für Claude Code in diesem Repo.
> Beim Start eines neuen Projekts aus diesem Template: Abschnitt "Projekt" unten ausfüllen,
> den Rest (Stack/Struktur/Konventionen) nur anpassen wenn vom Standard abgewichen wird.

## Projekt

- **Name:** <project-name>
- **Zweck:** <eine bis zwei Sätze: was macht die App, für wen?>
- Details siehe [docs/concept.md](docs/concept.md), [docs/process.md](docs/process.md), [docs/plan.md](docs/plan.md)

## Stack

- Backend: Python 3.12, FastAPI, SQLAlchemy, Pydantic, Alembic
- Datenbank: PostgreSQL (via Docker Compose)
- Frontend: Jinja2 Templates, Tailwind CSS (self-hosted, Theme in `tailwind/input.css`,
  Build via `.\tools\build-css.ps1`) — Design-Basis: [docs/design.html](docs/design.html)
- Qualität: Ruff (Linting + Formatting), Pyright (Typprüfung), pytest
- Plattform: Windows, Docker Desktop

## Projektstruktur

- `app/api/` → FastAPI-Routen (keine Businesslogik)
- `app/models/` → SQLAlchemy-Modelle
- `app/schemas/` → Pydantic-Schemas
- `app/services/` → Businesslogik
- `app/templates/` → Jinja2 HTML (Basis: `base.html`)
- `app/static/` → CSS, JS, Bilder
- `alembic/` → DB-Migrationen
- `tests/` → pytest, Struktur spiegelt `app/`
- `docs/` → Konzepte, Plan, API-Beschreibung, Design, Betrieb, Journal, To-Dos

## Konventionen

- Deutsche Texte (Code-Kommentare, UI-Texte/Templates, Commit-Messages, Doku,
  Journal-/To-Do-Einträge) mit echten Umlauten (ä, ö, ü, Ä, Ö, Ü) schreiben — keine
  Ersatzschreibung (ae/oe/ue). Schweizer Schreibweise: kein ß, stattdessen ss. Alle Dateien als
  UTF-8 (ohne BOM) speichern.
- Routen delegieren an Services — keine Businesslogik in `app/api/`.
- Jede Schema-Änderung an einem Modell → eigene Alembic-Migration.
- Ruff-konformer Code, Typ-Hints überall.
- Neue Endpunkte in `docs/api.md` dokumentieren.
- Kleine, fokussierte Commits — ein Fragment aus `docs/plan.md` pro Commit.
- Dependencies: direkte Abhängigkeiten in `pyproject.toml` deklarieren, installiert wird nur
  aus den gepinnten Lock-Dateien `requirements.txt` (Laufzeit) und `requirements-dev.txt`
  (inkl. Ruff/pytest). Nach jeder Änderung beide mit `uv pip compile` neu erzeugen — das
  exakte Kommando steht im Kopf der jeweiligen Lock-Datei.

## Branching & CI/CD

- `main`: Hauptentwicklungsstand. Feature-Branches werden per Pull Request hierhin
  zurückgemerged.
- `prod`: Produktions-/Live-Stand. Wird per Pull Request aus `main` aktualisiert, sobald
  die CI auf `main` erfolgreich ist.
- Neue Features: eigener Branch `feature/<kurzname>` ab `main`, per Pull Request zurück
  nach `main` mergen.
- Release nach `prod`: Pull Request `main` → `prod`, nur mergen wenn alle CI-Checks
  (Ruff, pytest) erfolgreich sind.
- Hotfixes: Branch `hotfix/<kurzname>` ab `prod` abzweigen, per Pull Request nach `prod`
  mergen und denselben Fix anschliessend per Pull Request/Cherry-Pick auch nach `main`
  zurückspielen, damit die Branches nicht divergieren.
- Branch Protection (einmalig einrichten): für `main` und `prod` Pull Requests sowie
  bestandene CI-Checks als Pflicht voraussetzen — ohne das ist jede QS oben nur eine
  Empfehlung, kein Gate, weil direkt auf `main` gepusht werden kann. Auf privaten Repos im
  GitHub-Free-Plan ist die Funktion gesperrt (sowohl klassische Branch Protection als auch
  Rulesets — HTTP 403 "Upgrade to GitHub Pro or make this repository public"); sobald das
  Repo public ist oder ein bezahlter Plan greift, einrichten mit:
  ```
  gh api repos/<org>/<repo>/branches/main/protection -X PUT --input - <<'EOF'
  {
    "required_status_checks": {"strict": true, "contexts": ["test", "security"]},
    "enforce_admins": false,
    "required_pull_request_reviews": {"required_approving_review_count": 1},
    "restrictions": null
  }
  EOF
  ```
  Analog für `prod`, falls der Branch existiert. Bis dahin ersetzt das PR-Template
  (`.github/pull_request_template.md`) und Disziplin ("immer per PR") die fehlende Sperre.

## Qualitätssicherung nach jedem Fragment

```
ruff check .
ruff format .
pyright
pytest                   # braucht die Dev-DB: docker compose up -d db
alembic upgrade head     # falls Schema geändert wurde
alembic check            # Modell und Migrationen müssen übereinstimmen
.\tools\build-css.ps1    # falls Templates oder tailwind/input.css geändert wurden
```

Tests verwenden die Fixtures aus `tests/conftest.py` (`db_session` für Service-Tests,
`client` für API-Tests) — Transaktion mit Rollback pro Test gegen die echte PostgreSQL.

**Diese Schritte sind nicht optional und nicht nur Empfehlung — sie sind als harte Gates
verankert, nicht nur als Text hier:**
- Claude Code führt `ruff check`/`format` automatisch nach jedem Datei-Edit aus
  (`.claude/settings.json` → `PostToolUse`-Hook, `tools/hooks/post_edit_lint.py`) und die
  volle QS, bevor eine Aufgabe als erledigt gilt (`Stop`-Hook, `tools/hooks/stop_gate.py`).
  Schlägt ein Hook fehl, muss der Agent das Problem beheben, bevor er weitermachen kann.
- Für Menschen, GitHub Copilot und Codex (die keine Claude-Code-Hooks bekommen) übernimmt
  **pre-commit** dieselbe Rolle: `.venv\Scripts\pre-commit.exe install` einmalig pro Klon,
  danach laufen Ruff und ein Secret-Scan (gitleaks) automatisch bei jedem `git commit`
  (siehe `.pre-commit-config.yaml`).
- Die GitHub-CI ist die letzte, verbindliche Instanz — sie prüft dasselbe plus was lokal
  ggf. fehlt (z.B. `pytest` ohne laufende Dev-DB).

## Sicherheit

CI-Job `security` (`.github/workflows/ci.yml`) läuft bei jedem Push/PR automatisiert:

- **gitleaks**: Secret-Scan über den gesamten Git-Verlauf.
- **pip-audit**: bekannte CVEs in `requirements.txt` und `requirements-dev.txt`.
- **Ruff-Regelgruppe `S`** (flake8-bandit, Teil von `ruff check`): unsichere Code-Muster
  wie ungeprüfte `subprocess`-Aufrufe oder hartcodierte Passwörter.

Der `security-engineer`-Agent reviewt zusätzlich, was diese Tools nicht sehen (Business-Logik,
Auth/Berechtigungen, Fehlerbehandlung) — vor Merges sicherheitsrelevanter Änderungen einsetzen.

## Betriebsreife (Logging, Fehlerbehandlung, Health-Checks)

- **Logging**: `app/core/logging.py` konfiguriert strukturiertes JSON-Logging (auch für
  Uvicorns Access-/Error-Logs) — `logging.getLogger(__name__)` verwenden, keine `print()`-Debug-
  Ausgaben im Code belassen.
- **Fehlerbehandlung**: `app/main.py` hat einen globalen Exception-Handler — unbehandelte
  Exceptions werden serverseitig mit Stacktrace geloggt, der Client bekommt nur eine generische
  Meldung (`{"detail": "Interner Serverfehler"}`), nie Stacktrace/SQL/Pfade. Bewusste
  Fehler-Responses (`HTTPException`) weiterhin gezielt mit sinnvollen, aber nicht-internen
  `detail`-Texten auslösen.
- **Health-Checks**: `GET /health` (Liveness, kein DB-Zugriff) und `GET /health/ready`
  (Readiness inkl. `SELECT 1` gegen die DB, `503` wenn nicht erreichbar) — siehe
  [docs/api.md](docs/api.md). Für Monitoring/Orchestrierung `/health/ready` verwenden.

## Spezialisierte Subagents

Für fokussierte Arbeit stehen Rollen-Subagents in [.claude/agents/](.claude/agents/) zur Verfügung:

- `lead-developer` — Architektur, Umsetzungsplan, Code-Review auf Konventionen
- `backend-developer` — FastAPI/SQLAlchemy/Pydantic/Alembic
- `frontend-developer` — Jinja2-Templates mit Tailwind
- `qa-engineer` — pytest, Docker, CI
- `security-engineer` — Sicherheitsreview (OWASP Top 10)

Diese Subagents verwenden dieselben Rollen wie `docs/agents/*.md` (für GitHub Copilot).

## Journal & To-Dos

- [docs/journal.md](docs/journal.md): fortlaufendes Arbeitsprotokoll. Nach jedem abgeschlossenen
  Fragment einen kurzen Eintrag ergänzen (Datum, Rolle, was/warum, Folgeaufgaben).
- [docs/todo.md](docs/todo.md): Aufgaben-Liste für alle Rollen. Fällt während der Arbeit etwas
  auf, das in den Bereich einer anderen Rolle fällt (siehe "Nicht deine Aufgabe" je Rolle), dort
  als To-Do mit Rollen-Tag eintragen statt selbst umzusetzen. Vor Start einer Aufgabe offene
  To-Dos für die eigene Rolle prüfen.

## Workflow für neue Features

1. Anforderung in `docs/concept.md` / `docs/process.md` ergänzen.
2. `lead-developer` erstellt/aktualisiert `docs/plan.md`.
3. Feature-Branch `feature/<kurzname>` ab `main` erstellen.
4. Fragmentiert umsetzen: ein Schritt aus dem Plan → implementieren → testen → committen — der
   `/fragment`-Skill orchestriert genau diesen Zyklus inkl. Definition-of-Done-Checkliste.
5. Vor jedem Commit: Qualitätssicherung (siehe oben) — technisch erzwungen durch die
   Claude-Code-Hooks/`pre-commit` (siehe oben), nicht nur Konvention.
6. Journal-Eintrag in `docs/journal.md` ergänzen; ggf. Folge-To-Dos in `docs/todo.md` anlegen.
7. Pull Request `feature/<kurzname>` → `main`, nach erfolgreicher CI mergen.
