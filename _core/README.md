# _core — Stammdaten

Dieses Verzeichnis enthält die geteilten Grunddaten, die alle Agents lesen.

**Schreibregel:** Nur der Haupt-Orchestrator darf in `_core/` schreiben.
Kein Agent schreibt direkt hier hinein.

| Datei | Inhalt |
|---|---|
| `company-profile.md` | Firmenprofil mit Platzhaltern — beim Onboarding befüllen |
| `agents-registry.md` | Übersicht aller aktiven Agents und Skills |
