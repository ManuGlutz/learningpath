# Projekt-Kontext für GitHub Copilot

> Beim Start eines neuen Projekts aus diesem Template: Abschnitt "Projekt" ausfüllen.

## Projekt

- **Name:** <project-name>
- **Zweck:** <eine bis zwei Sätze: was macht die App, für wen?>
- Details siehe `docs/concept.md`, `docs/process.md`, `docs/plan.md`

## Stack

- Backend: Python 3.12, FastAPI, SQLAlchemy, Pydantic, Alembic
- Datenbank: PostgreSQL (via Docker Compose)
- Frontend: Jinja2 Templates, Tailwind CSS (self-hosted, Theme in `tailwind/input.css`,
  Build via `.\tools\build-css.ps1` nach Template-Änderungen) — Design-Basis: `docs/design.html`
- Qualität: Ruff (Linting + Formatting), Pyright (Typprüfung), pytest
- Plattform: Windows, Docker Desktop

## Projektstruktur

- `app/api/` → FastAPI-Routen (keine Businesslogik)
- `app/models/` → SQLAlchemy-Modelle
- `app/schemas/` → Pydantic-Schemas
- `app/services/` → Businesslogik
- `app/templates/` → Jinja2 HTML
- `docs/` → Konzepte, Plan, API-Beschreibung, Design, Betrieb, Journal, To-Dos

## Konventionen

- Deutsche Texte (Code-Kommentare, UI-Texte/Templates, Commit-Messages, Doku,
  Journal-/To-Do-Einträge) mit echten Umlauten (ä, ö, ü, Ä, Ö, Ü) schreiben — keine
  Ersatzschreibung (ae/oe/ue). Schweizer Schreibweise: kein ß, stattdessen ss. Alle Dateien als
  UTF-8 (ohne BOM) speichern.
- Routen delegieren an Services — keine Logik in `api/`.
- Alle Schema-Änderungen via Alembic-Migration.
- Ruff-konformer Code, Typ-Hints überall.
- Dependencies: direkte Abhängigkeiten in `pyproject.toml` deklarieren, installiert wird nur
  aus den gepinnten Lock-Dateien `requirements.txt` / `requirements-dev.txt`. Nach jeder
  Änderung beide mit `uv pip compile` neu erzeugen (Kommando im Kopf der Lock-Dateien).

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

Diese Schritte sind Pflicht, nicht optional. `pre-commit` (einmalig einrichten:
`.venv\Scripts\pre-commit.exe install`) prüft Ruff und Secrets automatisch bei jedem
`git commit` — die GitHub-CI ist die letzte, verbindliche Instanz.

## Sicherheit

CI-Job `security` läuft automatisiert: gitleaks (Secret-Scan über die Git-Historie),
pip-audit (CVEs in `requirements.txt`/`requirements-dev.txt`), Ruff-Regelgruppe `S`
(unsichere Code-Muster). Für alles, was Tools nicht sehen (Auth, Business-Logik,
Fehlerbehandlung): `docs/agents/security.md` vor Merges sicherheitsrelevanter Änderungen.

## Betriebsreife

`app/core/logging.py` konfiguriert strukturiertes JSON-Logging (`logging.getLogger(__name__)`
verwenden, kein `print()`). `app/main.py` hat einen globalen Exception-Handler: unbehandelte
Fehler werden serverseitig geloggt, der Client bekommt nur eine generische Meldung, nie
Stacktrace/SQL/Pfade. `GET /health` (Liveness) und `GET /health/ready` (inkl. DB-Check,
`503` bei Nichterreichbarkeit) — siehe `docs/api.md`.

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
  bestandene CI-Checks als Pflicht voraussetzen. Auf privaten Repos im GitHub-Free-Plan
  gesperrt (Pro/Team/Enterprise oder öffentliches Repo nötig) — exaktes Kommando in
  `CLAUDE.md`. Bis dahin: `.github/pull_request_template.md` und Disziplin.

## Journal & To-Dos

- `docs/journal.md`: nach jedem abgeschlossenen Fragment einen kurzen Eintrag ergänzen (Datum,
  Rolle, was/warum, Folgeaufgaben).
- `docs/todo.md`: Aufgaben für die eigene oder eine andere Rolle eintragen (Rollen-Tag), z.B.
  wenn etwas auffällt, das ausserhalb der aktuellen Rolle liegt. Vor Arbeitsbeginn offene
  To-Dos für die eigene Rolle prüfen.

## Rollen-Agenten

Für fokussierte Aufgaben eine Rollendatei aus `docs/agents/` referenzieren, z.B.:

```
@workspace #file:docs/agents/backend.md #file:docs/plan.md Implementiere Schritt 2: ...
```

Verfügbare Rollen: `lead.md`, `backend.md`, `frontend.md`, `qa.md`, `security.md`.
