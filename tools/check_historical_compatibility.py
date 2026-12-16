#!/usr/bin/env python3
"""Check queued C sources and local headers for historical GCC compatibility."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INCLUDE = re.compile(r'^\s*#\s*include\s+"([^"]+)"')
FORBIDDEN = [
    (re.compile(r'^\s*#\s*include\s*[<"]stdint\.h[>"]', re.MULTILINE), "stdint.h is not a pinned historical dependency"),
    (re.compile(r'//'), "C++ comment syntax is not C89 source"),
    (re.compile(r'\binline\b'), "inline keyword is not C89 source"),
    (re.compile(r'\b_Static_assert\b'), "C11 static assertion is not C89 source"),
    (re.compile(r'\btypeof\s*\('), "GNU typeof is outside the shared C89 subset"),
    (re.compile(r'\bfor\s*\(\s*(unsigned|signed|short|long|int|char)\b'), "declaration in for initializer is not C89 source"),
]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def source_for(row: dict[str, str], source_root: Path) -> Path:
    if row.get("matrix_source_path"):
        return ROOT / row["matrix_source_path"]
    key = row["function_key"].replace(":", "__")
    return source_root / f"{key}.c"


def audit_source(source: Path) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    if not source.is_file():
        return [{"path": str(source), "kind": "missing-source", "detail": "source file does not exist"}]
    text = source.read_text(encoding="utf-8", errors="ignore")
    for pattern, detail in FORBIDDEN:
        if pattern.search(text):
            findings.append({"path": str(source), "kind": "c89-syntax", "detail": detail})
    for line in text.splitlines():
        match = INCLUDE.match(line)
        if not match:
            continue
        dependency = (source.parent / match.group(1)).resolve()
        if not dependency.is_file():
            findings.append({"path": str(source), "kind": "missing-include", "detail": match.group(1)})
        else:
            findings.extend(audit_source(dependency))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", type=Path, required=True)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    queue = args.queue.resolve()
    source_root = args.source_root.resolve()
    findings: list[dict[str, str]] = []
    seen: set[Path] = set()
    for row in rows(queue):
        source = source_for(row, source_root).resolve()
        if source in seen:
            continue
        seen.add(source)
        findings.extend(audit_source(source))
    report = {
        "schema": 1,
        "queue": str(queue),
        "source_root": str(source_root),
        "sources": len(seen),
        "findings": findings,
        "compatible": not findings,
    }
    if args.output:
        output = args.output.resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
