#!/usr/bin/env python3
"""vault-linter.py — Report-only structural, Dataview, depth, and PII linter for Obsidian Second Brain vaults.

Reads a Markdown vault without mutating any note; reports dead Dataview FROM paths,
unbalanced HTML block markers, retired tags, human-layer folder depth violations (>3),
and accidental phone/WhatsApp ID leaks (by file:line only, never echoing PII).
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

PHONE_RX = re.compile(r"(?<![\w/.:=-])(?:\+?91[\s-]?)?[6-9]\d{4}[\s-]\d{5}(?![\w])|\+\d{1,3}[\s-]\d{3,4}[\s-]\d{3,4}[\s-]\d{3,4}")
WA_RX = re.compile(r"\b\d{8,15}@(?:s\.whatsapp\.net|c\.us|g\.us)\b")
MARK_RX = re.compile(r"<!--\s*([a-z0-9_-]+):(start|end)\b[^>]*-->")
CODE_RX = re.compile(r"^```(dataview|dataviewjs|tasks)\s*$")
FROM_RX = re.compile(r'FROM\s+"([^"]+)"', re.I)


def lint_vault(vault_dir: Path, retired_tags: set[str] | None = None, max_depth: int = 3) -> dict:
    retired_tags = retired_tags or {"status/done"}
    issues: dict[str, list[str]] = collections.defaultdict(list)
    file_count = 0

    for root, dirs, files in os.walk(vault_dir):
        rel_dir = os.path.relpath(root, vault_dir)
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "bot-inbox"]
        for fn in sorted(files):
            if not fn.endswith(".md"):
                continue
            file_count += 1
            full = Path(root) / fn
            rel = str(full.relative_to(vault_dir))
            parts = Path(rel).parts
            if len(parts) - 1 > max_depth:
                issues["shallow_surface_depth"].append(f"{rel}: folder depth {len(parts)-1} exceeds {max_depth}")

            lines = full.read_text(encoding="utf-8", errors="replace").splitlines()
            inq = None
            qbuf: list[str] = []
            open_markers: dict[str, int] = {}

            for lineno, line in enumerate(lines, 1):
                m = CODE_RX.match(line.strip())
                if m and not inq:
                    inq = (m.group(1), lineno)
                    qbuf = []
                    continue
                if inq:
                    if line.strip() == "```":
                        qtext = "\n".join(qbuf)
                        for target in FROM_RX.findall(qtext):
                            if not target.startswith("#") and not (vault_dir / target).exists() and not (vault_dir / f"{target}.md").exists():
                                issues["dead_dataview_path"].append(f'{rel}:{inq[1]} FROM "{target}" missing')
                        inq = None
                    else:
                        qbuf.append(line)
                    continue

                if PHONE_RX.search(line):
                    issues["pii_phone_number"].append(f"{rel}:{lineno}")
                if WA_RX.search(line):
                    issues["pii_whatsapp_id"].append(f"{rel}:{lineno}")
                for rt in retired_tags:
                    if f"#{rt}" in line or f" {rt}" in line:
                        issues["retired_tag"].append(f"{rel}:{lineno} ({rt})")

                for mm in MARK_RX.finditer(line):
                    name, kind = mm.group(1), mm.group(2)
                    if kind == "start":
                        open_markers[name] = lineno
                    elif kind == "end":
                        if name not in open_markers:
                            issues["unmatched_marker"].append(f"{rel}:{lineno} end without start ({name})")
                        else:
                            open_markers.pop(name, None)

            for name, ln in open_markers.items():
                issues["unmatched_marker"].append(f"{rel}:{ln} unclosed marker ({name})")

    return {"vault": str(vault_dir), "files_scanned": file_count, "issue_counts": {k: len(v) for k, v in issues.items()}, "issues": dict(issues)}


def main() -> int:
    ap = argparse.ArgumentParser(description="Report-only Obsidian Second Brain vault linter.")
    ap.add_argument("vault", nargs="?", default="vaults/knowledge-garden")
    ap.add_argument("--strict", action="store_true", help="Exit 1 if any issue is found")
    args = ap.parse_args()

    report = lint_vault(Path(args.vault).resolve())
    print(json.dumps(report, indent=2))
    if args.strict and report["issue_counts"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
