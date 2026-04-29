# Team: Client Onboarding

Neue Kunden-Instanzen aufbauen — Profil, Repo, Verzeichnisstruktur.

## Zuständigkeiten

| Bereich | Beschreibung |
|---|---|
| IWK-Parse | IWK-Excel einlesen und Kundenprofil erstellen |
| Repo-Erstellung | GitHub-Repo aus Template anlegen |
| Profil-Eincheckung | Kundenprofil ins Repo committen |

## Workflow

1. IWK-Datei → `data/incoming/`
2. parse-iwk Skill → `data/<client_id>/profile.md`
3. create-client-repo Skill → GitHub-Repo anlegen und befüllen

## Skills

| Skill | Zweck |
|---|---|
| parse-iwk | IWK-Excel → Markdown-Profil |
| create-client-repo | GitHub-Repo für Kunden anlegen |
