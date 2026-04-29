---
name: wiki-lint
description: >
  Prüft das Wiki auf Frontmatter-Vollständigkeit, defekte Wikilinks,
  verwaiste Seiten, Duplikate und Index-Konsistenz.
  Aktiviere wenn "wiki-lint", "Wiki prüfen" oder "Qualitätscheck" genannt wird.
tools: Read, Write, Bash, Glob, Grep
---

# Wiki-Lint

## Prüfungen

| Prüfung | Auto-Fix |
|---|---|
| A: Frontmatter-Vollständigkeit | Nur `updated`-Datum |
| B: Summary nach Haupttitel | Nein — melden |
| C: Defekte Wikilinks | Ja — mit `~~[[link]]~~` markieren |
| D: Verwaiste Seiten | Nein — melden |
| E: Duplikat-Erkennung | Nein — Vorschlag erstellen |
| F: Index-Konsistenz | Ja — fehlende Einträge ergänzen |
| G: Ingest-Queue | Nein — Hinweis ausgeben |

## Report-Format

```
Wiki-Lint abgeschlossen — YYYY-MM-DD
Geprüfte Seiten: {X}
AUTOMATISCH BEHOBEN ({Y}): ...
ZUR MANUELLEN PRÜFUNG ({Z}): ...
GESAMT-STATUS: {SAUBER | WARNUNG | FEHLER}
```

Report auch in `_logs/lint-{YYYY-MM-DD}.md` speichern.
