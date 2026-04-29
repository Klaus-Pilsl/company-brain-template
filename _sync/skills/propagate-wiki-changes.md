---
name: propagate-wiki-changes
description: >
  Erkennt neue Wiki-Artikel die noch nicht im Index sind
  und ergänzt wiki/_index.md automatisch.
  Aktiviere wenn neue .md Dateien in wiki/topics/ vorhanden sind.
tools: Read, Write, Bash
---

## Logik

1. Finde alle `wiki/topics/**/*.md`
2. Prüfe ob jede Datei in `wiki/_index.md` referenziert ist
3. Fehlende Einträge: automatisch ergänzen mit Datum + Pfad
