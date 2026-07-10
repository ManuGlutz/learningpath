---
name: fragment
description: Orchestriert die Umsetzung eines einzelnen Schritts aus docs/plan.md nach dem Vibe-Coding-Zyklus (Schritt lesen → Fehlerfall-Tests mitdenken → implementieren → volle QS mit Belegen → Selbst-Review gegen CLAUDE.md → Journal). Verwenden, um einen Plan-Schritt sauber und nachvollziehbar abzuschliessen, z.B. "/fragment Schritt 2" oder "/fragment docs/plan.md Schritt 3: User-Modell".
---

# Ein Fragment sauber abschliessen

Setzt **einen** Schritt aus `docs/plan.md` um — nicht mehr. Ziel ist nicht nur lauffähiger
Code, sondern ein Fragment, das ein Reviewer ohne Rückfragen mergen kann: getestet,
dokumentiert, nachvollziehbar begründet.

Die technische QS (Ruff, Pyright, pytest, Coverage, `alembic check`) wird bereits durch die
Claude-Code-Hooks erzwungen (`tools/hooks/`) — die kannst du nicht umgehen. Dieser Skill
deckt das ab, was Hooks *nicht* erzwingen können: die richtige Reihenfolge, echte
Fehlerfall-Abdeckung, keine Platzhalter, und dass Doku/Journal/Plan tatsächlich stimmen.

## Ablauf

1. **Scope festlegen.** Welcher Schritt aus `docs/plan.md`? Falls nicht im Argument
   angegeben: den ersten unerledigten Schritt (`- [ ]`) nehmen. Ist der Schritt zu gross für
   einen einzelnen Commit (mehrere Modelle, mehrere Endpunkte, Frontend *und* Backend), ihn
   in `docs/plan.md` in kleinere Teilschritte aufbrechen statt einen Riesen-Commit zu bauen.
2. **Offene To-Dos prüfen.** `docs/todo.md` nach offenen Punkten für die betroffene(n) Rolle(n)
   durchsuchen — die haben Vorrang oder gehören mit erledigt, wenn sie denselben Code betreffen.
3. **Fehlerfälle mitdenken, bevor du implementierst.** Nicht nur "was soll passieren", sondern
   auch: welche ungültigen Eingaben, welche Nicht-gefunden-Fälle, welche Constraint-Verletzungen
   sind für diesen Schritt relevant? Die werden Teil der Tests in Schritt 5 — sie hier schon zu
   benennen verhindert reinen Happy-Path-Code.
4. **Implementieren**, Schichtentrennung einhalten (Modell → Schema → Service → Route bzw.
   Template). Bei Bedarf die passenden Subagenten nutzen (`backend-developer`,
   `frontend-developer`, `qa-engineer`) — sonst direkt umsetzen.
5. **Tests schreiben:** Erfolgsfall **und** die in Schritt 3 benannten Fehlerfälle. Über die
   Fixtures aus `tests/conftest.py` (`db_session`, `client`), keine eigene Teststrategie.
6. **QS ausführen und den tatsächlichen Output zeigen** — nicht nur behaupten, dass es
   funktioniert:
   ```
   ruff check .
   ruff format .
   pyright
   pytest --cov=app --cov-report=term-missing
   alembic upgrade head && alembic check   # nur bei Schema-Änderungen relevant, aber immer sicher
   .\tools\build-css.ps1                   # nur bei Template-/CSS-Änderungen
   ```
   Schlägt etwas fehl: beheben, nicht ignorieren oder mit `# type: ignore`/`# noqa` ohne
   Begründung stumm schalten.
7. **Definition of Done** — erst wenn alle Punkte zutreffen, gilt der Schritt als fertig:
   - [ ] Kein `TODO`, `FIXME`, `pass` oder sonstiger Platzhalter im neuen/geänderten Code.
   - [ ] Tests für Erfolgsfall **und** mindestens einen Fehlerfall vorhanden und grün.
   - [ ] QS (Schritt 6) lief tatsächlich und war grün — Output wurde gezeigt, nicht behauptet.
   - [ ] Neue/geänderte Endpunkte in `docs/api.md` dokumentiert.
   - [ ] Schichtentrennung, Typ-Hints, Konventionen aus `CLAUDE.md` eingehalten.
   - [ ] Bei Schema-Änderung: Migration existiert und `alembic check` ist sauber.
8. **Journal-Eintrag** in `docs/journal.md` ergänzen (was/warum, betroffene Bereiche,
   offene Folgeaufgaben). Folgeaufgaben für andere Rollen als To-Do mit Rollen-Tag in
   `docs/todo.md` anlegen — nicht selbst fachfremd umsetzen.
9. **`docs/plan.md` aktualisieren:** den Schritt als erledigt markieren — erst nachdem
   Schritt 7 vollständig erfüllt ist, nicht vorher.
10. **Committen:** ein Fragment = ein Commit, Message beschreibt das *Warum*, nicht nur das
    *Was* (siehe `git log` für den Stil in diesem Repo).

## Wenn etwas nicht passt

- Fachliche Anforderung unklar oder `docs/plan.md`-Schritt widersprüchlich: nachfragen statt
  eine Annahme stillschweigend zu treffen.
- Schritt betrifft eine fremde Rolle (z.B. Backend-Schritt braucht Frontend-Änderung): den
  eigenen Teil abschliessen, den Rest als To-Do mit Rollen-Tag in `docs/todo.md` anlegen.
- QS bleibt trotz mehrerer Versuche rot: nicht committen. Lieber den Stand als Zwischenschritt
  im Journal festhalten und den Blocker benennen, als einen roten Commit zu erzeugen.
