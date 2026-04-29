# Wiki — Karpathy-Prinzip

Das Wiki ist die einzige Source of Truth für dauerhaftes Wissen.

**Prinzip:** Alles Wichtige landet im Wiki — keine Information zweimal,
keine veralteten Kopien.

## Struktur

| Pfad | Inhalt |
|---|---|
| `wiki/topics/` | Wiki-Artikel nach Bereichen |
| `wiki/_index.md` | Übersicht aller Artikel |
| `wiki/_ingest/` | Eingang für neue Inhalte (nicht versioniert) |
| `wiki/skills/` | Wiki-Skills (ingest, lint) |

## Bereiche

`company` | `processes` | `products` | `customers` | `hr` | `finance` | `knowledge`

## Workflow

1. Roh-Inputs → `wiki/_ingest/`
2. `/wiki-ingest` ausführen → Artikel werden in `topics/` geschrieben
3. `/wiki-lint` regelmäßig ausführen → Qualität sichern
