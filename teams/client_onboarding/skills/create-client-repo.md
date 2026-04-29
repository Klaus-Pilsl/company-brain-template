---
name: create-client-repo
description: >
  Erstellt ein neues GitHub-Repo für einen Kunden basierend auf dem
  company-brain-template. Aktiviere wenn ein neuer Kunde ongeboardet wird.
tools: Bash
---

## Ablauf

1. `gh auth status` — prüfen
2. `gh repo create Klaus-Pilsl/<client_id>-brain --private --template Klaus-Pilsl/company-brain-template`
3. `gh repo clone Klaus-Pilsl/<client_id>-brain ../<client_id>-brain`
4. Profil einfügen und committen
5. Repo-URL ausgeben
