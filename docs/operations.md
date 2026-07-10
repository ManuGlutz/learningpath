# Betrieb

> Betriebs-Steckbrief der Anwendung — beim Aufsetzen des Projekts ausfüllen und aktuell
> halten. Ziel: Jede Person im Team kann im Störungsfall nachvollziehen, wo die App läuft,
> wie deployt wird und wie man zurückrollt.

## Umgebung

| | |
| --- | --- |
| Zielserver / Plattform | <z.B. VM "srv-app-01", Docker Compose> |
| URL intern/extern | <https://...> |
| Verantwortlich (Betrieb) | <Name / Team> |
| Registry-Image | ghcr.io/<org>/<repo>:prod |

## Deployment

1. Pull Request `main` → `prod` mergen (CI muss grün sein).
2. Der Workflow [.github/workflows/deploy.yml](../.github/workflows/deploy.yml) baut das
   Image und pusht es nach GHCR.
3. <Wie kommt das Image auf den Server? z.B. SSH: `docker compose -f compose.prod.yml pull && docker compose -f compose.prod.yml up -d`>

Migrationen laufen automatisch beim Container-Start (`entrypoint.sh` → `alembic upgrade head`).

## Rollback

- <z.B. vorheriges Image-Tag (`type=sha` aus dem Deploy-Workflow) in compose.prod.yml
  eintragen und `up -d`; bei Schema-Änderungen zusätzlich `alembic downgrade <rev>` prüfen>

## Backups

| | |
| --- | --- |
| Was | PostgreSQL-Datenbank (Volume `db_data`) |
| Wie | <z.B. nächtlicher `pg_dump` per Cron/Task auf Backup-Share> |
| Aufbewahrung | <z.B. 30 Tage> |
| Restore getestet am | <Datum — regelmässig testen!> |

## Logs & Monitoring

- Logs: `docker compose -f compose.prod.yml logs -f app` <bzw. zentrales Logging, falls vorhanden>
- Healthcheck: `GET /health` <in Monitoring/Uptime-Check eintragen>

## Secrets

- Alle Secrets liegen in `.env` auf dem Zielserver (nicht im Repo, nicht im Image).
- <Wo ist die .env gesichert / wer hat Zugriff? z.B. Passwort-Manager des Teams>
