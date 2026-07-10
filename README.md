# 🚀 Vibe Coding Base

<p>
  <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="PostgreSQL 16" src="https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white">
  <img alt="Docker Compose" src="https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-4-38BDF8?logo=tailwindcss&logoColor=white">
  <img alt="Ruff" src="https://img.shields.io/badge/Linting-Ruff-D7FF64?logo=ruff&logoColor=black">
  <img alt="pytest" src="https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Template repository" src="https://img.shields.io/badge/Template-repository-2EA44F?logo=github&logoColor=white">
</p>

Basis-Template für interne Business-Anwendungen: Python · FastAPI · PostgreSQL · Docker ·
Jinja2 + Tailwind · VS Code · Windows. Enthält vorkonfigurierte Agenten-Rollen (Claude Code +
GitHub Copilot), Design-Vorgaben und ein lauffähiges Grundgerüst.

Details zum Stack und den Hintergründen: [vibe-coding-cheatsheet.html](vibe-coding-cheatsheet.html).

## ✨ Features

- 🐍 **FastAPI** + SQLAlchemy + Pydantic + Alembic — sauber strukturiertes Backend-Grundgerüst
- 🐘 **PostgreSQL** via Docker Compose, inkl. Nginx als Reverse Proxy
- 🎨 **Jinja2 + Tailwind CSS** (self-hosted, inkl. Inter-Font — kein CDN, DSGVO/DSG-konform)
  mit fertigem Design-System ([docs/design.html](docs/design.html))
- 🤖 **5 Agenten-Rollen** für Claude Code & GitHub Copilot (Lead, Backend, Frontend, QA, Security)
- 📓 **Journal & Todo-System** für rollenübergreifende Zusammenarbeit
- ⚙️ **`init.ps1`** für die schnelle Einrichtung neuer Projekte aus diesem Template
- ✅ **Ruff + Pyright + pytest (Coverage-Gate) + GitHub Actions** vorkonfiguriert, technisch
  erzwungen über Hooks/pre-commit/CI (nicht nur Konvention)
- 🛡️ **Security automatisiert**: pip-audit, gitleaks, Ruff-Security-Regeln, Dependabot
- 📈 **Betriebsreif**: strukturiertes JSON-Logging, genereller Exception-Handler ohne
  Detail-Leaks, Liveness-/Readiness-Health-Checks

## 🎨 Design-Vorschau

So sehen Apps aus diesem Template aus ([docs/design.html](docs/design.html) — lokal im
Browser öffnen für die interaktive Referenz). Klick aufs Bild zeigt die komplette Seite
(Farben, Typografie, Login, Dashboard, Formular-Wizard, Komponenten):

<!-- Screenshots aktualisieren (Edge headless, aus dem Repo-Root):
     msedge --headless --screenshot=docs/img/design-preview.png --window-size=1440,2200 --hide-scrollbars file:///<repo>/docs/design.html
     msedge --headless --screenshot=docs/img/design-preview-full.png --window-size=1440,12550 --hide-scrollbars file:///<repo>/docs/design.html -->
[<img alt="Vorschau des Design-Systems" src="docs/img/design-preview.png" width="720">](docs/img/design-preview-full.png)

## 🆕 Neues Projekt aus diesem Template starten

**Variante A — GitHub Template Repository (empfohlen):**

1. Auf der Seite dieses Repos **"Use this template" → "Create a new repository"** klicken, Name
   und Sichtbarkeit des neuen Projekt-Repos wählen.
2. Neues Repo lokal klonen.

**Variante B — Lokale Kopie ohne GitHub-Template:**

1. Ordner kopieren (oder als ZIP entpacken), `.git/` löschen.
2. `git init`, `git add -A`, `git commit -m "Initial commit"` und bei Bedarf
   `git remote add origin <neue-repo-url>` + `git push -u origin main`.

**Danach (beide Varianten):**

3. ⚙️ `.\init.ps1` ausführen — fragt Projektname und Zweck ab und übernimmt sie automatisch in
   `pyproject.toml`, `CLAUDE.md` und `.github/copilot-instructions.md`, erstellt zudem `.env` aus
   `.env.example`. Löscht sich am Ende auf Wunsch selbst.
   - Alternativ manuell: `pyproject.toml` (`name`), `CLAUDE.md`/`.github/copilot-instructions.md`
     (Abschnitt **"Projekt"**: Name, Zweck) und `.env.example` → `.env` anpassen
     (`.env` ist gitignored).
4. 📋 `docs/concept.md` und `docs/process.md` mit den fachlichen Anforderungen des neuen Projekts
   befüllen (siehe Platzhalter in den Dateien).
5. 📓 `docs/journal.md` und `docs/todo.md` sind leer/mit Vorlage — bei Bedarf erste Einträge
   ergänzen.
6. 🎨 CSS bauen (nötig, weil das generierte `app/static/css/app.css` nicht eingecheckt ist):
   ```
   .\tools\build-css.ps1
   ```
   Nach Template-Änderungen wiederholen — oder mit `-Watch` laufen lassen.
7. 🐳 Lokal starten:
   ```
   docker compose up -d
   ```
   App: http://localhost:8080 · API-Doku: http://localhost:8080/docs · Liveness: `/health` ·
   Readiness (inkl. DB-Check): `/health/ready`

## 🗂️ Struktur

```
app/
├── main.py            # Einstiegspunkt, Router-Registrierung
├── core/config.py     # Pydantic Settings (.env)
├── db.py              # SQLAlchemy Engine/Session
├── api/               # FastAPI-Routen
├── models/            # SQLAlchemy-Modelle
├── schemas/           # Pydantic-Schemas
├── services/          # Businesslogik
├── templates/         # Jinja2 (base.html = Layout-Basis)
└── static/            # CSS, JS, Bilder
alembic/                # DB-Migrationen
tailwind/               # Tailwind-Quelle (input.css: Theme/Farben)
tools/                  # build-css.ps1 (Tailwind-Build, lädt CLI nach tools/bin/)
tests/                  # pytest, Struktur spiegelt app/
docs/
├── concept.md          # Was soll die App tun? (ausfüllen)
├── process.md          # Workflows/Statusübergänge (ausfüllen)
├── api.md              # API-Beschreibung (wächst mit dem Projekt)
├── plan.md             # Umsetzungsplan (vom lead-developer-Agenten gepflegt)
├── operations.md       # Betriebs-Steckbrief: Deploy, Backup, Rollback (ausfüllen)
├── journal.md          # Fortlaufendes Arbeitsprotokoll aller Rollen
├── todo.md             # Aufgaben-Liste, auch rollenübergreifend
├── design.html         # Design-System / UI-Referenz (Tailwind, Glutz-Farben)
└── agents/             # Rollenbeschreibungen für GitHub Copilot & Codex
.claude/
├── agents/             # Subagents für Claude Code (gleiche Rollen wie docs/agents/)
├── skills/             # z.B. /new-resource zum Scaffolden einer CRUD-Ressource
└── settings.json       # Permissions für häufige Befehle (ruff, pytest, alembic, docker)
```

Im Root liegen zusätzlich `CLAUDE.md` (Claude Code) und `AGENTS.md` (Codex) mit den
Projekt-Konventionen — werden von `init.ps1` automatisch befüllt.

## 📦 Dependencies

Direkte Abhängigkeiten stehen in [pyproject.toml](pyproject.toml); installiert wird aus den
gepinnten Lock-Dateien `requirements.txt` (Laufzeit, Docker-Image) und `requirements-dev.txt`
(zusätzlich Ruff/pytest — für CI und lokale Entwicklung). Nach Änderungen an
`pyproject.toml` beide Lock-Dateien neu erzeugen (Werkzeug: [uv](https://docs.astral.sh/uv/)):

```
uv pip compile pyproject.toml --universal --python-version 3.12 -o requirements.txt
uv pip compile pyproject.toml --group dev --universal --python-version 3.12 -o requirements-dev.txt
```

Hinweis: In Netzwerken mit TLS-Inspektion zusätzlich `--system-certs` angeben. Betrifft nur
`uv` — `pip-audit` und der gitleaks-Download in `pre-commit` haben keine entsprechende Option
und können in solchen Netzwerken lokal fehlschlagen; die CI (ohne TLS-Inspektion) ist davon
nicht betroffen und bleibt die verbindliche Instanz.

## 🧪 Tests

`pytest` läuft gegen die echte PostgreSQL aus Docker Compose (kein SQLite) — vorher
`docker compose up -d db` ausführen. Die Fixtures in [tests/conftest.py](tests/conftest.py)
kapseln die Strategie: `db_session` (Transaktion mit Rollback pro Test) für Service-Tests,
`client` (TestClient mit `get_db`-Override) für API-Tests. Falls Port 5432 auf dem Rechner
schon belegt ist: `POSTGRES_HOST_PORT` in `.env` anpassen und `DATABASE_URL` für die Tests
entsprechend setzen.

Die CI erzwingt eine Mindest-Testabdeckung von 80 % auf `app/`
(`pytest --cov=app --cov-fail-under=80`) — ohne Tests für neuen Code schlägt der Build fehl.

## ✅ Qualitäts-Gates

QS ist kein Vorschlag, sondern technisch erzwungen — an drei Stellen, redundant:

1. **Claude Code**: Hooks in [.claude/settings.json](.claude/settings.json) lassen Ruff
   nach jedem Datei-Edit laufen und blockieren das Abschliessen einer Aufgabe, bis Lint,
   Format und (falls die Dev-DB läuft) pytest sauber sind
   ([tools/hooks/](tools/hooks/)).
2. **Menschen, GitHub Copilot, Codex**: `pre-commit` prüft dieselben Dinge plus einen
   Secret-Scan (gitleaks) bei jedem `git commit`. Einrichtung: `.venv\Scripts\pre-commit.exe install`.
3. **CI**: die verbindliche letzte Instanz — läuft immer, unabhängig vom lokalen Setup.

Zusätzlich prüft der CI-Job `security` automatisiert auf bekannte CVEs in den Dependencies
(pip-audit), Secrets in der gesamten Git-Historie (gitleaks) und unsichere Code-Muster
(Ruff-Regelgruppe `S`, z.B. ungeprüfte `subprocess`-Aufrufe). [Dependabot](.github/dependabot.yml)
hält Python-, Docker- und GitHub-Actions-Abhängigkeiten aktuell.

## 🤖 Agenten-Rollen

Dieselben 5 Rollen stehen für Claude Code (`.claude/agents/`), GitHub Copilot und Codex
(`docs/agents/`) zur Verfügung:

| Rolle | Claude Code | Copilot | Codex |
| --- | --- | --- | --- |
| 🏛️ Lead Developer — Architektur, Plan, Reviews | `lead-developer` | `#file:docs/agents/lead.md` | `docs/agents/lead.md` |
| ⚙️ Backend Developer — FastAPI/SQLAlchemy/Services | `backend-developer` | `#file:docs/agents/backend.md` | `docs/agents/backend.md` |
| 🎨 Frontend Developer — Jinja2 + Tailwind | `frontend-developer` | `#file:docs/agents/frontend.md` | `docs/agents/frontend.md` |
| ✅ QA / DevOps — pytest, Docker, CI | `qa-engineer` | `#file:docs/agents/qa.md` | `docs/agents/qa.md` |
| 🔒 Security Engineer — OWASP-Review | `security-engineer` | `#file:docs/agents/security.md` | `docs/agents/security.md` |

Bei Codex wird die Rollendatei nicht referenziert, sondern im Prompt zum Lesen
angegeben (siehe `AGENTS.md`, Abschnitt "Rollen-Agenten").

## 🔄 Workflow

1. Anforderung in `docs/concept.md` / `docs/process.md` ergänzen.
2. `lead-developer`-Agent erstellt/aktualisiert `docs/plan.md`.
3. Fragmentiert umsetzen — der `/fragment`-Skill orchestriert einen Plan-Schritt komplett
   (Fehlerfälle mitdenken, implementieren, testen, QS mit Belegen, Journal, Plan-Update);
   für neue CRUD-Ressourcen zusätzlich `/new-resource` zum Scaffolden.
4. QS ist technisch erzwungen (Hooks/pre-commit/CI), nicht nur Konvention — siehe
   [✅ Qualitäts-Gates](#-qualitäts-gates) oben.
5. Eintrag in `docs/journal.md` ergänzen; Folgeaufgaben für andere Rollen als To-Do mit
   Rollen-Tag in `docs/todo.md` anlegen (siehe [docs/journal.md](docs/journal.md) und
   [docs/todo.md](docs/todo.md)).

Details siehe [CLAUDE.md](CLAUDE.md).

## 🌳 Branches & CI/CD

- `main` = Entwicklungsstand, `prod` = Live-Stand.
- Features: Branch `feature/<name>` ab `main`, per Pull Request zurück nach `main`.
- Release: Pull Request `main` → `prod`, nur mergen wenn die CI grün ist.
- Hotfixes: Branch `hotfix/<name>` ab `prod`, per Pull Request nach `prod` und
  anschliessend zurück nach `main`.
- Deploy: Push auf `prod` baut das Image und pusht es nach GHCR
  ([.github/workflows/deploy.yml](.github/workflows/deploy.yml)). Produktions-Start auf dem
  Zielserver: `docker compose -f compose.prod.yml up -d` — Migrationen laufen automatisch
  beim Container-Start. Betriebs-Details (Backup, Rollback, Logs):
  [docs/operations.md](docs/operations.md).
- Jeder PR nutzt [.github/pull_request_template.md](.github/pull_request_template.md)
  (QS-Checkliste, Security-Review-Hinweis, Journal).

Details und Branch-Protection-Hinweise (inkl. Plan-Einschränkung auf privaten Repos):
siehe [CLAUDE.md](CLAUDE.md).
