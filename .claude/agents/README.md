# .claude/agents/

Hier werden die Subagent-Definitionen für Claude Code abgelegt.

## Namenskonvention

`{team}--{rolle}.md`

Beispiele:
- `orchestrator--main.md`
- `consulting--team.md`
- `client_onboarding--orchestrator.md`
- `sync--orchestrator.md`

## Format

```markdown
---
name: agent-name
description: >
  Trigger-Beschreibung — wann wird dieser Agent aktiviert?
tools: Read, Write, Bash, Glob, Grep
---

Hier kommt der System-Prompt des Agents.
```

## Beim Onboarding

Kopiere die benötigten Agents aus LeadWise Brain oder klausp-skills
und passe sie an die Firma an.
