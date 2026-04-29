# company-brain-template

Template für neue Company-Brain-Instanzen auf Basis von LeadWise Brain.

## Neue Instanz erstellen

```bash
# 1. Repo aus Template erstellen
gh repo create <kunde>-brain --private --template Klaus-Pilsl/company-brain-template

# 2. Lokal klonen
gh repo clone Klaus-Pilsl/<kunde>-brain ../<kunde>-brain

# 3. IWK-Datei nach incoming/ kopieren
cp /pfad/zur/IWK.xlsx teams/client_onboarding/data/incoming/

# 4. In Claude Code starten
# "Onboarding starten" → client_onboarding--orchestrator übernimmt
# Platzhalter werden automatisch befüllt
```

## Struktur

| Verzeichnis | Inhalt |
|---|---|
| `_core/` | Stammdaten — company-profile, agents-registry |
| `_sync/` | Sync-Orchestrator — Registry-Check, Core-Propagation, Decisions |
| `wiki/` | Wissensmanagement (Karpathy-Prinzip) |
| `teams/` | Consulting, BizDev, Client Onboarding, Knowledge, Admin |
| `decisions/` | Entscheidungsdokumentation |
| `.claude/` | Agents und Skills für Claude Code |

## Platzhalter

Alle `{{PLATZHALTER}}` werden beim ersten Onboarding durch den
client_onboarding--orchestrator automatisch befüllt.

## Template-Quelle

[github.com/Klaus-Pilsl/company-brain-template](https://github.com/Klaus-Pilsl/company-brain-template)
Destilliert aus [LeadWise Brain](https://github.com/Klaus-Pilsl/leadwise-brain) — Phase 7, 2026-04-29
