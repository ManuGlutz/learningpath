# API-Beschreibung

> Ergänzt die automatische OpenAPI-Doku unter `/docs`. Hier stehen fachliche Erklärungen,
> Beispiel-Payloads und Hinweise, die in der generierten Doku fehlen.

## Health

### `GET /health`

Einfacher Health-Check, z.B. für Monitoring oder Container-Orchestrierung. Prüft nicht
die Datenbankverbindung, sondern nur, dass die Anwendung läuft und Anfragen verarbeitet.

**Response-Beispiel:**

```json
{
  "status": "ok"
}
```

### `GET /health/ready`

Readiness-Check für Monitoring/Orchestrierung (z.B. Load-Balancer): prüft zusätzlich per
`SELECT 1`, ob die Datenbank erreichbar ist. `200` bei Erfolg, `503` wenn die DB nicht
erreichbar ist.

**Response-Beispiel (200):**

```json
{
  "status": "ready"
}
```

**Response-Beispiel (503):**

```json
{
  "status": "unavailable"
}
```

---

## Beispiel-Vorlage für künftige Ressourcen

> Der folgende Abschnitt dient als Vorlage und beschreibt keine real existierende
> Ressource. Beim Hinzufügen neuer Endpunkte entsprechend ersetzen oder ergänzen.

### `GET /<ressource>`

Liefert <...>.

**Response-Beispiel:**

```json
[
  { "id": 1, "name": "Beispiel" }
]
```

### `POST /<ressource>`

<Beschreibung, Beispiel-Request/Response, Validierungsregeln, Fehlerfälle>
