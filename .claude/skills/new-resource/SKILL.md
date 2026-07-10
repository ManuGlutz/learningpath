---
name: new-resource
description: Scaffoldet eine neue CRUD-Ressource (Modell, Schema, Service, API-Router, Migration, Tests, optional Template) nach den Konventionen aus CLAUDE.md. Verwenden wenn ein neuer Datentyp/Endpunkt aus docs/plan.md umgesetzt werden soll, z.B. "/new-resource Order: id, customer_name, status, created_at".
---

# Neue Ressource scaffolden

Lege für eine neue Ressource (z.B. "Order" mit Feldern `customer_name: str`, `status: str`,
`created_at: datetime`) alle Bausteine gemäss der Projektstruktur aus `CLAUDE.md` an.
Verwende den Singular für Datei-/Klassennamen (`order`, `Order`) und Plural für
API-Pfade (`/orders`).

## Schritte

1. **Modell** — `app/models/<name>.py`: SQLAlchemy-Modell, erbt von `app.models.base.Base`,
   Tabellenname im Plural (`__tablename__ = "orders"`), `id` als Primary Key.

2. **Schemas** — `app/schemas/<name>.py`: Pydantic-Modelle `<Name>Create`, `<Name>Update`
   (alle Felder optional), `<Name>Read` (inkl. `id`, `from_attributes = True`).

3. **Service** — `app/services/<name>_service.py`: reine Funktionen `create`, `get`, `list`,
   `update`, `delete`, jeweils mit `db: Session` als erstem Parameter. Kein FastAPI-Import.

4. **API-Router** — `app/api/<name>s.py` (Plural): `APIRouter(prefix="/<name>s", tags=["<name>s"])`
   mit Endpunkten `GET /`, `POST /`, `GET /{id}`, `PUT /{id}`, `DELETE /{id}`. Routen delegieren
   ausschliesslich an den Service, kein direkter DB-Zugriff. 404 bei nicht gefundener ID.

5. **Router registrieren** — in `app/main.py` den neuen Router importieren und mit
   `app.include_router(...)` einbinden.

6. **Migration** — `alembic revision --autogenerate -m "add <name>s table"` ausführen
   (vorher das neue Modell in `alembic/env.py` importieren, damit Autogenerate es erkennt).
   Generierte Migration kurz auf Plausibilität prüfen, danach mit `alembic check`
   verifizieren, dass Modell und Migration übereinstimmen (die CI erzwingt das ohnehin).

7. **Tests** — ausschliesslich die Fixtures aus `tests/conftest.py` verwenden (keine eigene
   Engine/Session/TestClient-Konstruktion, keine SQLite-Sonderwege):
   - `tests/services/test_<name>_service.py`: Unit-Tests für die Service-Funktionen mit der
     `db_session`-Fixture (Transaktion mit Rollback pro Test).
   - `tests/api/test_<name>s.py`: Integrationstests für alle Endpunkte (Erfolgsfall + 404)
     mit der `client`-Fixture (`get_db` ist dort bereits auf die Test-Session umgebogen).

8. **Doku** — neue Endpunkte in `docs/api.md` ergänzen (Pfad, Beispiel-Request/Response).

9. **Optional Template** — falls im Plan vorgesehen: `app/templates/<name>s.html`
   (`{% extends "base.html" %}`) für eine einfache Listenansicht, Design gemäss
   `docs/design.html`.

## Abschluss

`ruff check .`, `pyright` und `pytest` ausführen. Erst danach den Schritt in `docs/plan.md` als erledigt
markieren.
