---
name: check-registry-consistency
description: >
  Vergleicht agents-registry.md mit den echten Agent-Dateien in
  .claude/agents/. Meldet Abweichungen. Aktiviere wenn "registry
  prüfen", "konsistenz check" oder "sync" erwähnt wird.
tools: Read, Bash
---

## Logik

1. Lese alle Einträge aus `_core/agents-registry.md`
2. Prüfe für jeden Eintrag: existiert `.claude/agents/<name>.md`?
3. Prüfe umgekehrt: gibt es `.claude/agents/*.md` ohne Registry-Eintrag?
4. Ausgabe: ✅ konsistent ODER Liste der Abweichungen
