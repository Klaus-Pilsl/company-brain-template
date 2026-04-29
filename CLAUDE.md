# {{FIRMENNAME}} — Company Brain

> Dieses Repo wurde erstellt mit company-brain-template von Klaus-Pilsl.
> Ersetze alle {{PLATZHALTER}} beim ersten Onboarding.

## Zweck

Zentrales Wissens- und Agenten-System für {{FIRMENNAME}}.
Berater: {{BERATER}} | Erstellt: {{DATUM}}

## Systemarchitektur

### Drei Datenschichten

| Schicht | Pfad | Zweck |
|---|---|---|
| Unternehmenswissen | `wiki/` | Dauerhaftes Wissen (Karpathy-Prinzip) |
| Stammdaten | `_core/` | Shared Facts — alle Agents lesen hier |
| Bewegungsdaten | `teams/{name}/` | Abteilungs-Daten, enkapsuliert |

## Wichtigste Agents

- `client_onboarding--orchestrator`: Neukunden onboarden
- `sync--orchestrator`: Repo konsistent halten
- `knowledge--wiki`: Wissen einpflegen und abfragen

## Wichtige Regeln

1. **Lies zuerst** `_core/company-profile.md` — dort stehen die Grunddaten.
2. **Schreibe niemals direkt** in `_core/` — nur über den Orchestrator.
3. **Logs** gehen in `_logs/` — niemals in `wiki/` oder `_core/`.
4. **Entscheidungen** dokumentieren in `decisions/`.
