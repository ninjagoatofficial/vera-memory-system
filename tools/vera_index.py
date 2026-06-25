#!/usr/bin/env python3
"""
VERA v2 Index Manager — SQLite-backed memory index.
Keeps index.db in sync with the markdown file tree.
Run via: python ~/.hermes/vera/vera_index.py [build|query|sync]

SQLite is FREE — built into Python's standard library.
"""
import os, sys, json, sqlite3, hashlib, time
from datetime import datetime

VERA_DIR = os.path.expanduser("~/.hermes/vera")
DB_PATH = os.path.join(VERA_DIR, "index.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    id TEXT PRIMARY KEY,
    relpath TEXT NOT NULL UNIQUE,
    title TEXT,
    tags TEXT,
    status TEXT,
    importance REAL DEFAULT 0.5,
    created_at TEXT,
    last_modified TEXT,
    last_accessed TEXT,
    token_estimate INTEGER,
    checksum TEXT,
    summary TEXT
);

CREATE TABLE IF NOT EXISTS links (
    source_id TEXT,
    target_id TEXT,
    relation TEXT,
    created_at TEXT,
    FOREIGN KEY(source_id) REFERENCES files(id),
    FOREIGN KEY(target_id) REFERENCES files(id)
);

CREATE INDEX IF NOT EXISTS idx_tags ON files(tags);
CREATE INDEX IF NOT EXISTS idx_importance ON files(importance);
CREATE INDEX IF NOT EXISTS idx_status ON files(status);
"""

def get_checksum(path):
    try:
        with open(path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()[:16]
    except: return ""

def estimate_tokens(path):
    try:
        with open(path, 'r') as f:
            return len(f.read()) // 4  # rough estimate
    except: return 0

def extract_frontmatter(path):
    """Extract YAML-like frontmatter tags from markdown files."""
    tags = ""
    status = ""
    title = ""
    try:
        with open(path, 'r') as f:
            content = f.read()
        lines = content.split('\n')
        for line in lines[:15]:
            if line.startswith('tags:'):
                tags = line.replace('tags:', '').strip().strip('[]').strip()
            if line.startswith('status:'):
                status = line.replace('status:', '').strip()
        # First heading is title
        for line in lines:
            if line.startswith('# ') and not line.startswith('# VERA'):
                title = line.replace('# ', '').strip()
                break
    except: pass
    return title, tags, status

def build_index():
    """Scan ALL markdown files in the vera tree and build/rebuild index.db."""
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    
    # Clear existing entries for fresh build
    conn.execute("DELETE FROM files")
    
    files_found = 0
    for root, dirs, filenames in os.walk(VERA_DIR):
        if '.git' in dirs: dirs.remove('.git')
        for fn in filenames:
            if not fn.endswith('.md'): continue
            if fn == 'INDEX.md': continue  # INDEX is always loaded, not indexed
            
            relpath = os.path.relpath(os.path.join(root, fn), VERA_DIR)
            title, tags, status = extract_frontmatter(os.path.join(root, fn))
            cs = get_checksum(os.path.join(root, fn))
            tokens = estimate_tokens(os.path.join(root, fn))
            mtime = datetime.fromtimestamp(os.path.getmtime(os.path.join(root, fn))).isoformat()
            
            # Determine importance from tags/status
            importance = 0.5
            if status == 'active' or status == 'running': importance = 0.8
            if status == 'ready': importance = 0.7
            if status == 'archived' or status == 'on_hold': importance = 0.2
            
            file_id = fn.replace('.md', '')
            
            conn.execute("""INSERT OR REPLACE INTO files 
                (id, relpath, title, tags, status, importance, last_modified, checksum, token_estimate)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (file_id, relpath, title, tags, status, importance, mtime, cs, tokens))
            files_found += 1
    
    conn.commit()
    conn.close()
    print(f"✅ Index built: {files_found} files indexed in {DB_PATH}")

def query_index(sql, params=()):
    """Run a SQL query on the index. Safe for SELECT only."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute(sql, params)
        results = [dict(row) for row in cur.fetchall()]
        return results
    finally:
        conn.close()

def interactive_query():
    """Simple CLI for querying the index."""
    print("VERA Index Query Tool")
    print("  .all        — show all indexed files")
    print("  .active     — show active projects")
    print("  .tags X     — search by tag")
    print("  .search X   — search by title/name")
    print("  .stats      — show index stats")
    print("  .help       — show this")
    print("  .quit       — exit")
    print()
    
    while True:
        try:
            cmd = input("vera> ").strip()
            if not cmd: continue
            if cmd == '.quit': break
            elif cmd == '.all':
                rows = query_index("SELECT relpath, title, tags, importance FROM files ORDER BY importance DESC")
            elif cmd == '.active':
                rows = query_index("SELECT relpath, title, tags, importance FROM files WHERE status IN ('active','running','ready','building') ORDER BY importance DESC")
            elif cmd.startswith('.tags '):
                tag = cmd[6:].strip()
                rows = query_index("SELECT relpath, title, tags, importance FROM files WHERE tags LIKE ?", (f'%{tag}%',))
            elif cmd.startswith('.search '):
                term = cmd[8:].strip()
                rows = query_index("SELECT relpath, title, tags, importance FROM files WHERE relpath LIKE ? OR title LIKE ?", (f'%{term}%', f'%{term}%'))
            elif cmd == '.stats':
                rows = query_index("SELECT COUNT(*) as count, ROUND(AVG(importance),2) as avg_imp, ROUND(AVG(token_estimate),0) as avg_tok FROM files")
            else:
                print("Unknown command")
                continue
            
            if rows:
                if isinstance(rows[0], dict) and 'count' in rows[0]:
                    print(f"Total: {rows[0]['count']} files, avg importance: {rows[0]['avg_imp']}, avg tokens: {rows[0]['avg_tok']}")
                else:
                    for r in rows:
                        imp = "🔴" if r['importance'] >= 0.8 else ("🟡" if r['importance'] >= 0.5 else ("⚪" if r['importance'] >= 0.3 else "⬜"))
                        print(f"  {imp} {r['relpath']} — {r['title'] or 'Untitled'} [{r['tags'] or 'no tags'}]")
            else:
                print("  No results")
            print()
        except KeyboardInterrupt: break
        except Exception as e: print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == 'build':
            build_index()
        elif sys.argv[1] == 'query' and len(sys.argv) > 2:
            rows = query_index(sys.argv[2])
            for r in rows:
                print(json.dumps(r, indent=2))
        elif sys.argv[1] == 'query':
            interactive_query()
        elif sys.argv[1] == 'sync':
            build_index()
            print("Index synced with file tree.")
        else:
            print("Usage: python vera_index.py [build|query|sync]")
    else:
        # Default: show active projects summary
        build_index()
        rows = query_index("SELECT relpath, title, importance FROM files ORDER BY importance DESC LIMIT 10")
        print("\n📋 Top 10 VERA entries by importance:")
        for r in rows:
            print(f"  {'🔴' if r['importance']>=0.8 else '🟡'} {r['relpath']} — {r['title']}")
