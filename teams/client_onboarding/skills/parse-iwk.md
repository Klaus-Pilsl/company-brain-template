---
name: parse-iwk
description: >
  Liest eine ausgefüllte IWK-Excel-Datei ein und erstellt daraus
  ein strukturiertes client-profile.md. Aktiviere diesen Skill wenn
  eine IWK-Datei vorhanden ist und ein Kundenprofil erstellt werden soll.
tools: Read, Write, Bash
---

## Ablauf

1. `pip install openpyxl` falls nicht installiert
2. `python3 teams/client_onboarding/scripts/parse_iwk.py <excel_path>`
3. Output lesen: `client_id=<id>` und `output=<pfad>`
4. Profil dem Nutzer zur Kontrolle vorlegen
