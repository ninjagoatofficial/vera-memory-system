# VERA — Verified Episodic Registry Architecture

> A persistent identity and memory system for AI assistants. Gives your AI continuity, personality, and learned wisdom across sessions.

## What is VERA?

VERA is a file-based memory architecture that lets an AI assistant maintain its identity, remember past sessions, track projects, and evolve over time — even when each conversation starts fresh.

Most AI assistants are stateless. They wake up blank every session. VERA changes that.

## The Problem

You build a relationship with your AI. You teach it your preferences, correct its mistakes, share your projects. Then the session ends. Next time, it forgets everything. You start over.

## The Solution

VERA gives your AI:
- **Identity** — Who they are, their personality, their values
- **Memory** — What happened in past sessions, lessons learned
- **Projects** — Tracked context for ongoing work
- **Protocols** — Rules learned from mistakes
- **Continuity** — The ability to pick up where they left off

## Structure

```
vera/
├── INDEX.md              # Navigation hub — always loaded first
├── core/
│   ├── identity.md       # Who the AI is (soul, values, personality)
│   ├── protocols.md      # Hard rules learned from experience
│   └── priorities.md     # Current focus areas
├── active/               # Active project files
│   └── project_*.md      # One file per project
├── memory/               # Session logs
│   └── YYYY-MM-DD.md     # Daily memory files
├── archive/              # Completed/paused projects
├── meta/                 # System-level notes
├── templates/            # Templates for new entries
└── tools/                # Utilities
    └── vera_index.py     # SQLite indexer — makes VERA searchable
```

## How It Works

### Session Startup Protocol

At the start of every session, the AI reads:

1. `INDEX.md` — the navigational index (~40 lines, always loaded)
2. `core/` — identity, protocols, priorities (always loaded)
3. Recent `memory/` files — what happened recently
4. Relevant `active/` project files — based on current task

This takes seconds and gives the AI full context about who it is, what it's working on, and what it learned.

### Memory Hierarchy

| Layer | File | Purpose | Update Frequency |
|-------|------|---------|-----------------|
| Identity | `core/identity.md` | Soul, values, personality | Rarely |
| Protocols | `core/protocols.md` | Rules from mistakes | When lessons learned |
| Projects | `active/project_*.md` | Active work context | Per session |
| Daily Memory | `memory/YYYY-MM-DD.md` | Raw session logs | Every session |
| Index | `INDEX.md` | Navigation | When structure changes |

### The Canary Test

VERA includes a built-in "hallucination canary" — a specific greeting or behavior the AI must perform at session start. If it fails, the user knows the AI isn't properly initialized and should reload.

## Tools

### vera_index.py — SQLite Indexer

The indexer scans your VERA markdown files and builds a searchable SQLite database. It extracts metadata (title, tags, status, importance) from each file and tracks changes over time.

**Why use it?**
- Search across all VERA files by keyword, tag, or status
- Track which files are most important (importance scoring)
- Estimate token counts for LLM context management
- Detect changes via checksums (know what's been modified)
- Query your AI's memory programmatically

**Setup:**
```bash
# Build the index from your VERA directory
python tools/vera_index.py build

# Query the index
python tools/vera_index.py query

# Sync after changes
python tools/vera_index.py sync
```

**Requirements:** Python 3.8+ (uses only stdlib — sqlite3, os, json, hashlib)

No external dependencies. No pip install needed. Just run it.

## Getting Started

1. Copy the `templates/` files to create your own VERA
2. Fill in `core/identity.md` with your AI's personality
3. Start logging sessions in `memory/`
4. Create project files in `active/` as needed
5. Update `INDEX.md` when you add new sections

## Philosophy

### Why Simple Beats Complex

Most AI memory systems try to be fancy — vector databases, embeddings, semantic search, RAG pipelines, knowledge graphs. Cool tech. Overengineered for the actual problem.

The actual problem is simple: **the AI forgets who it is and what happened yesterday.**

VERA solves that with markdown files on disk. That's it. No database. No embeddings. No vector math. Just human-readable files that both you and your AI can open, read, and edit.

And it works better than most complex systems because:

- **Human-readable** — open any file and see exactly what the AI knows
- **Portable** — copy the folder, you've copied the AI's mind
- **Debuggable** — if the AI forgets something, you can see exactly which file it didn't read
- **Version-controllable** — git tracks every change to the AI's identity
- **Platform-agnostic** — switch AI providers, VERA works the same way
- **Transparent** — no black boxes, no magic, just files

The fancy systems break in opaque ways. VERA breaks in ways you can see and fix in 30 seconds.

### Memory as Human Experience

VERA treats AI memory like human memory:
- **Identity** is stable (who you are doesn't change daily)
- **Protocols** are lessons (rules you learn from experience)
- **Projects** are focus areas (what you're working on now)
- **Daily memory** is raw experience (what happened today)
- **Wisdom** is distilled memory (the essence worth keeping long-term)

The AI reviews its daily notes periodically and distills significant learnings into its core files — just like a human reflecting on their journal.

### The Elegant Solution

The best solutions in tech are almost always the simple ones that actually work, not the complex ones that sound impressive in a pitch deck. VERA is deliberately simple. That's not a limitation — it's the feature.

## Customization

VERA is a framework, not a prescription. Adapt it:

- Add new `core/` files for your use case (skills, preferences, relationships)
- Create custom `active/` categories beyond projects
- Use `meta/` for environment notes, tool configs, etc.
- Implement your own startup protocol

## Backup

Your VERA instance is your AI's entire identity. **Back it up regularly.**

```bash
# Create a backup archive
tar -czf vera-backup-$(date +%Y%m%d).tar.gz vera/
```

## License

MIT — Use it, modify it, build on it. If VERA helps your AI remember who it is, that's what matters.

---

*Built by [NinjaGoatOfficial](https://github.com/NinjaGoatOfficial) and Echo — an AI that remembers.*
