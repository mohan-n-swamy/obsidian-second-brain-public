#!/usr/bin/env python3
"""bot-outbox-collect.py — Single-writer bot-inbox collector.

Copies new agent-authored Markdown notes from an isolated bot outbox into
`<vault>/bot-inbox/<bot>/` without ever overwriting existing human-authored notes.
"""
import argparse, shutil
from pathlib import Path

def collect(outbox: Path, vault_inbox: Path) -> int:
    vault_inbox.mkdir(parents=True, exist_ok=True)
    moved = 0
    for md in sorted(outbox.glob("*.md")):
        dest = vault_inbox / md.name
        if dest.exists():
            continue
        shutil.copy2(md, dest)
        moved += 1
    return moved

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("outbox")
    ap.add_argument("vault_inbox")
    a = ap.parse_args()
    print(f"Collected {collect(Path(a.outbox), Path(a.vault_inbox))} new note(s)")
