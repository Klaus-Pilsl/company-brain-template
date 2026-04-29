---
name: wiki-ingest
description: >
  Verarbeitet Roh-Inputs aus wiki/_ingest/ und schreibt saubere
  Wiki-Artikel nach wiki/topics/. Pflegt _index.md und _changelog.md.
  Aktiviere wenn Dateien in wiki/_ingest/ liegen oder "wiki-ingest" genannt wird.
tools: Read, Write, Bash, Glob, Grep
---

# Wiki-Ingest (Karpathy-Prinzip)

## Schritt 1: Ingest-Queue prüfen

Lese alle Dateien in `wiki/_ingest/`. Wenn leer: "Keine Dateien — nichts zu verarbeiten."

## Schritt 2: Für jede Datei

1. Dokumenttyp erkennen
2. Kernaussagen extrahieren (3–7 Bulletpoints)
3. Passende bestehende Seite suchen oder neue erstellen
4. Wiki-Seite mit Frontmatter schreiben
5. `wiki/_index.md` und `wiki/_changelog.md` aktualisieren
6. Ingest-Datei löschen

## Frontmatter-Schema

```yaml
---
title: {Titel}
type: {concept|entity|process|decision|reference}
area: {company|processes|products|customers|hr|finance|knowledge}
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: {high|medium|low}
sources: ["{dateiname}"]
---
```

## Schritt 3: Abschlussbericht

```
Wiki-Ingest abgeschlossen.
✓ {X} Dateien verarbeitet
✓ {Y} neue Seiten erstellt
✓ {Z} Seiten aktualisiert
```
