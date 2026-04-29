---
name: log-decision
description: >
  Erfasst eine neue Entscheidung strukturiert in decisions/.
  Aktiviere immer wenn: "Entscheidung treffen", "wir haben
  entschieden", "neue Entscheidung", "decision loggen".
tools: Read, Write
---

## Ablauf

1. Frage den User: Titel, Owner, Auswirkung (gering/mittel/hoch), betroffene Bereiche
2. Erstelle `decisions/{YEAR}/<YYYY-MM-DD>-<slug>.md` aus `decisions/template.md`
3. Trage Eintrag in `decisions/_index.md` ein
4. Schlage vor welche Agents/Dateien propagiert werden müssen
