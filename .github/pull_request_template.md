<!--
Kurz beschreiben, was und warum. Der Diff zeigt das Was — hier gehört das Warum hin.
-->

## Was & Warum



## Checkliste

- [ ] QS lokal grün: `ruff check`, `ruff format --check`, `pyright`, `pytest` (Coverage ≥ 80 %).
- [ ] Bei Schema-Änderung: Alembic-Migration erstellt, `alembic check` sauber.
- [ ] Bei neuen/geänderten Endpunkten: [`docs/api.md`](../docs/api.md) aktualisiert.
- [ ] Bei sicherheitsrelevanten Änderungen (Auth, Input-Validierung, Secrets, externe
      Schnittstellen): Review durch `security-engineer` erfolgt.
- [ ] Eintrag in [`docs/journal.md`](../docs/journal.md) ergänzt.
- [ ] Falls Templates/`tailwind/input.css` geändert: `.\tools\build-css.ps1` ausgeführt,
      `app/static/css/app.css` ist aktuell (nicht eingecheckt, aber CI baut es neu).

## Test-Hinweise

<!-- Was wurde wie getestet? Womit lässt sich das Ergebnis nachvollziehen? -->
