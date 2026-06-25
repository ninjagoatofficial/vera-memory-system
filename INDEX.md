# VERA — Index

> Navigational index for everything VERA knows. Always loaded at session start.
> Last updated: [DATE]

## Core (always loaded)
- `core/identity.md` — Who the AI is, personality, values
- `core/protocols.md` — Hard rules learned from experience
- `core/priorities.md` — Current focus areas

## Active Projects (load on demand)
<!-- Add your active projects here -->
- `active/project_example.md` — Example project template

## Memory (load most recent)
<!-- Daily session logs go here -->
- `memory/YYYY-MM-DD.md` — Session log template

## Archive (load only when searched)
<!-- Completed or paused projects move here -->

## Templates
- `templates/project_template.md` — Template for new project files
- `templates/memory_template.md` — Template for daily memory files
- `templates/protocol_template.md` — Template for new protocols

## Lookup
- To find something: search `active/` or `memory/` directories
- To load a file: use the paths listed above

## Session Startup Protocol (Customize This)
At the START of every session, before doing ANYTHING else:
1. **Read `INDEX.md`** — this file. Always loaded.
2. **Read `core/` directory** — identity.md, protocols.md, priorities.md
3. **Check `memory/` for recent files** — load last 1-2 daily memory files
4. **Load relevant project files** — only the ones needed for current task
5. **Perform canary test** — greet user by name (or your chosen canary)

---
*This index is the map. Update it when you add new sections or files.*
