#!/usr/bin/env python3
"""
UI/UX Studio — Zero-Dependency Static RTL, BiDi & WCAG 2.2 AA Auditor
Scans frontend source files and reports exact file:line findings by severity (P0-P2).

Usage:
  python3 audit-ui.py [path] [--json]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

EXTENSIONS = {".tsx", ".jsx", ".html", ".htm", ".vue", ".svelte", ".css", ".scss", ".razor", ".cshtml"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "out", "coverage", "__pycache__"}

RE_PHYSICAL_TW = re.compile(
    r"""(?<![\w:-])(?:(?:ml|mr|pl|pr|left|right|rounded-l|rounded-r)-[\w.\[\]/]+|(?:border-l|border-r)(?:-[\w.\[\]/]+)?|text-left|text-right)(?![\w-])"""
)
RE_OUTLINE_NONE = re.compile(r"""(?:outline-none|outline\s*:\s*(?:none|0)\b)""")
RE_FOCUS_REPLACEMENT = re.compile(r"""(?:focus-visible:|focus:ring|focus-visible\b)""")
RE_PERSIAN = re.compile(r"""[\u0600-\u06FF]""")
RE_FA_BAD_TYPO = re.compile(r"""(?<![\w-])(?:italic|tracking-wide|tracking-wider|tracking-widest)(?![\w-])""")
RE_LTR_INPUT = re.compile(r"""<input\b[^>]*\btype\s*=\s*["'](?:email|tel|url)["'][^>]*>""", re.IGNORECASE)
RE_IMG_TAG = re.compile(r"""<img\b[^>]*>""", re.IGNORECASE)


def audit_file(path: Path, root: Path) -> list[dict]:
    findings: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings

    rel = str(path.relative_to(root)) if path != root else path.name
    lines = text.splitlines()

    for idx, line in enumerate(lines, start=1):
        # 1. P0: outline-none without visible focus replacement
        if RE_OUTLINE_NONE.search(line) and not RE_FOCUS_REPLACEMENT.search(line):
            findings.append({
                "severity": "P0",
                "rule": "A11Y-FOCUS",
                "file": rel,
                "line": idx,
                "message": "Removes focus outline without a visible :focus-visible replacement.",
                "fix": "Replace with focus-visible:outline-2 focus-visible:outline-offset-2 or focus-visible:ring-2.",
            })

        # 2. P1: Physical Tailwind directional utilities instead of CSS logical properties
        if path.suffix not in {".css", ".scss"}:
            matches = RE_PHYSICAL_TW.findall(line)
            if matches and 'dir="ltr"' not in line and "dir='ltr'" not in line:
                sample = ", ".join(sorted(set(matches))[:4])
                findings.append({
                    "severity": "P1",
                    "rule": "RTL-LOGICAL",
                    "file": rel,
                    "line": idx,
                    "message": f"Hardcoded physical directional class(es): {sample}",
                    "fix": "Use CSS logical utilities (ms-*, me-*, ps-*, pe-*, start-*, end-*, text-start, text-end, border-s/e, rounded-s/e).",
                })

        # 3. P1: Persian text combined with italic or positive letter-spacing
        if RE_PERSIAN.search(line) and RE_FA_BAD_TYPO.search(line):
            findings.append({
                "severity": "P1",
                "rule": "FA-TYPO",
                "file": rel,
                "line": idx,
                "message": "Applies italic or positive letter-spacing to Persian text (breaks cursive glyph connections).",
                "fix": "Remove italic and tracking-wide* classes from Persian text.",
            })

        # 4. P1: email/tel/url input missing dir="ltr"
        for m in RE_LTR_INPUT.finditer(line):
            tag = m.group(0)
            if 'dir="ltr"' not in tag and "dir='ltr'" not in tag:
                findings.append({
                    "severity": "P1",
                    "rule": "BIDI-INPUT",
                    "file": rel,
                    "line": idx,
                    "message": "Technical input (email/tel/url) is missing dir=\"ltr\" isolation.",
                    "fix": "Add dir=\"ltr\" to prevent cursor and punctuation jumps in RTL layouts.",
                })

        # 5. P1: <img> missing alt attribute
        for m in RE_IMG_TAG.finditer(line):
            tag = m.group(0)
            if not re.search(r"""\balt\s*=""", tag, re.IGNORECASE):
                findings.append({
                    "severity": "P1",
                    "rule": "A11Y-IMG",
                    "file": rel,
                    "line": idx,
                    "message": "<img> element is missing an alt attribute.",
                    "fix": "Add descriptive alt=\"...\" (or alt=\"\" for purely decorative images).",
                })

    return findings


def scan_path(target: Path) -> tuple[int, list[dict]]:
    all_findings: list[dict] = []
    file_count = 0

    if target.is_file():
        return 1, audit_file(target, target)

    for dirpath, dirnames, filenames in os.walk(target):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in filenames:
            p = Path(dirpath) / fname
            if p.suffix.lower() in EXTENSIONS:
                file_count += 1
                all_findings.extend(audit_file(p, target))

    severity_order = {"P0": 0, "P1": 1, "P2": 2}
    all_findings.sort(key=lambda f: (severity_order.get(f["severity"], 9), f["file"], f["line"]))
    return file_count, all_findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Static RTL, BiDi & WCAG 2.2 AA UI Auditor")
    parser.add_argument("target", nargs="?", default=".", help="File or directory to scan (default: .)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 2

    file_count, findings = scan_path(target)

    if args.json:
        print(json.dumps({"target": str(target), "files_scanned": file_count, "count": len(findings), "findings": findings}, indent=2, ensure_ascii=False))
    else:
        counts = {"P0": 0, "P1": 0, "P2": 0}
        for f in findings:
            counts[f["severity"]] = counts.get(f["severity"], 0) + 1
        print(f"UI/UX Studio Audit — scanned {file_count} file(s) in {target}")
        print(f"Summary: {len(findings)} finding(s) (P0: {counts['P0']}, P1: {counts['P1']}, P2: {counts['P2']})")
        for f in findings:
            print(f"  [{f['severity']}] {f['rule']} {f['file']}:{f['line']} — {f['message']}")
            print(f"       Fix: {f['fix']}")

    return 1 if any(f["severity"] == "P0" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
