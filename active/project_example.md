# Task Manager App

> A simple web-based task manager for tracking daily todos and projects.

**Status:** Active
**Started:** 2026-06-01
**Last updated:** 2026-06-15

## What Is This?

A personal task management app built with React and a local JSON backend. Designed to be fast, minimal, and offline-first. No accounts, no cloud — just your tasks on your machine.

## Current State

- Basic CRUD operations working
- Local storage persistence implemented
- Drag-and-drop reordering in progress
- No styling yet (functional but ugly)

## Key Files / Locations

- **Main code:** `~/projects/task-manager/`
- **Config:** `~/projects/task-manager/config.json`
- **Data:** `~/projects/task-manager/data/tasks.json`

## Progress Log

### 2026-06-15 — Drag and Drop
- Implemented drag-and-drop using dnd-kit
- Works on desktop, broken on mobile touch events
- Decision: ship desktop version now, fix mobile later

### 2026-06-10 — CRUD Complete
- Create, read, update, delete all working
- Added keyboard shortcuts (Enter to add, Delete to remove)
- Learned: always validate input length before saving

### 2026-06-01 — Project Started
- Scaffolded React app with Vite
- Chose local JSON over SQLite for simplicity
- Decision: no backend server, keep it simple

## Decisions Made

| Decision | Date | Reasoning |
|----------|------|-----------|
| Use React + Vite | 2026-06-01 | Fast dev, good DX, easy to deploy |
| Local JSON storage | 2026-06-01 | No server needed, portable data |
| dnd-kit for drag-drop | 2026-06-15 | Best React DnD library, good docs |

## TODO

- [ ] Fix mobile touch drag-and-drop
- [ ] Add basic CSS styling
- [ ] Add due dates and priority flags
- [ ] Export to markdown feature
- [ ] Dark mode toggle

## Notes

This is a personal project — not planning to publish. Just need something that works for my own workflow. Keep it simple.

---
*Update this file at the end of every session where this project was touched.*
