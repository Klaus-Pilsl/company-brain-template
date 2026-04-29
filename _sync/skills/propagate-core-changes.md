---
name: propagate-core-changes
description: >
  Erkennt Änderungen in _core/ via git diff und propagiert
  relevante Updates an Team-CLAUDE.md Dateien.
  Aktiviere wenn _core/-Dateien geändert wurden.
tools: Read, Write, Bash
---

## Logik

1. `git diff HEAD~1 -- _core/`
2. Extrahiere geänderte Felder (Preise, Positionierung, Strategie)
3. Identifiziere betroffene Teams anhand ihrer CLAUDE.md
4. Füge einen "Letzte Änderung"-Block am Ende der CLAUDE.md ein:

```
> ⚠️ _core-Update vom {{DATUM}}: {{WAS HAT SICH GEÄNDERT}}
```

**Sicherheitsregel:** Niemals direkt in `_core/` schreiben.
