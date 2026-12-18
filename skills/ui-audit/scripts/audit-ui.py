#!/usr/bin/env python3
"""
UI/UX Studio v2.0 — Zero-Dependency Static RTL, BiDi, WCAG 2.2 AA & Motion Auditor
Scans frontend source files (including multi-line JSX/HTML tags and raw CSS)
and reports exact file:line findings by severity (P0-P2).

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

EXTENSIONS = {
    ".tsx", ".jsx", ".html", ".htm", ".vue", ".svelte",
    ".css", ".scss", ".razor", ".cshtml",
}
SKIP_DIRS = {
    "node_modules", ".git", "dist", "build", ".next", ".nuxt",
    ".svelte-kit", "out", "coverage", "__pycache__", ".venv", "venv",
}

# Line-level patterns
RE_PHYSICAL_TW = re.compile(
    r"""(?<![\w:-])(?:(?:ml|mr|pl|pr|left|right|rounded-l|rounded-r)-[\w.\[\]/]+|(?:border-l|border-r)(?:-[\w.\[\]/]+)?|text-left|text-right)(?![\w-])"""
)
RE_PHYSICAL_CSS = re.compile(
    r"""(?<![\w-])(?:margin-left|margin-right|padding-left|padding-right|border-left(?:-width|-color|-style)?|border-right(?:-width|-color|-style)?)\s*:|text-align\s*:\s*(?:left|right)\b""",
    re.IGNORECASE,
)
RE_OUTLINE_NONE = re.compile(r"""(?:outline-none|outline\s*:\s*(?:none|0)\b)""")
RE_FOCUS_REPLACEMENT = re.compile(r"""(?:focus-visible:|focus:ring|focus-visible\b)""")
RE_PERSIAN = re.compile(r"""[\u0600-\u06FF]""")
RE_FA_BAD_TYPO = re.compile(
    r"""(?<![\w-])(?:italic|tracking-wide|tracking-wider|tracking-widest)(?![\w-])"""
)
RE_ARABIC_FA_CHAR = re.compile(r"""[\u064a\u0643\u0649\u0660-\u0669]""")
RE_FA_LATIN_PUNCT = re.compile(
    r"""[\u0600-\u06FF]\s*[,;?]\s+[\u0600-\u06FF]|[\u0600-\u06FF]\?"""
)
RE_FA_AI_PROSE = re.compile(
    r"""(?:می[\u200c ]?باشد|لازم به ذکر است|شایان ذکر است|انجام پذیرفت|در راستای)"""
)
RE_ROW_REVERSE = re.compile(
    r"""(?<![\w-])flex-row-reverse(?![\w-])|flex-direction\s*:\s*row-reverse\b""",
    re.IGNORECASE,
)

# Motion craft patterns
RE_TRANSITION_ALL = re.compile(
    r"""(?<![\w-])transition-all(?![\w-])|transition\s*:\s*all\b""",
    re.IGNORECASE,
)
RE_SCALE_ZERO = re.compile(
    r"""(?<![\w-])scale-0(?![\w-])|scale\(\s*0(?:\.0+)?\s*\)""",
    re.IGNORECASE,
)
RE_EASE_IN_ONLY = re.compile(
    r"""(?<![\w-])ease-in(?!-out)(?![\w-])""",
    re.IGNORECASE,
)
RE_LAYOUT_TRANSITION = re.compile(
    r"""transition(?:-property)?\s*:[^;{}]*\b(?:width|height|top|left|right|bottom|margin|padding)\b""",
    re.IGNORECASE,
)

# Multi-line tag patterns (DOTALL)
RE_INPUT_TAG = re.compile(r"""<input\b[^>]*>""", re.IGNORECASE | re.DOTALL)
RE_INPUT_LTR_TYPE = re.compile(r"""\btype\s*=\s*["'](?:email|tel|url)["']""", re.IGNORECASE)
RE_IMG_TAG = re.compile(r"""<img\b[^>]*>""", re.IGNORECASE | re.DOTALL)
RE_ALT_ATTR = re.compile(r"""\balt\s*=""", re.IGNORECASE)
RE_DIR_LTR = re.compile(r"""\bdir\s*=\s*["']ltr["']""", re.IGNORECASE)


def _line_number_at(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def audit_file(path: Path, root: Path) -> list[dict]:
    findings: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return findings

    rel = str(path.relative_to(root)) if path != root else path.name
    lines = text.splitlines()
    is_css = path.suffix.lower() in {".css", ".scss"}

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

        # 2. P1: Physical directional utilities (Tailwind) or raw CSS properties
        if not is_css:
            matches = RE_PHYSICAL_TW.findall(line)
            if matches and not RE_DIR_LTR.search(line):
                sample = ", ".join(sorted(set(matches))[:4])
                findings.append({
                    "severity": "P1",
                    "rule": "RTL-LOGICAL",
                    "file": rel,
                    "line": idx,
                    "message": f"Hardcoded physical directional class(es): {sample}",
                    "fix": "Use CSS logical utilities (ms-*, me-*, ps-*, pe-*, start-*, end-*, text-start, text-end, border-s/e, rounded-s/e).",
                })
        else:
            css_matches = RE_PHYSICAL_CSS.findall(line)
            if css_matches and "direction: ltr" not in line.lower() and "/* ltr */" not in line.lower():
                findings.append({
                    "severity": "P1",
                    "rule": "RTL-CSS-LOGICAL",
                    "file": rel,
                    "line": idx,
                    "message": "Hardcoded physical CSS directional property (margin/padding/border left/right or text-align left/right).",
                    "fix": "Use CSS logical properties (margin-inline-start/end, padding-inline-start/end, border-inline-start/end, text-align: start/end).",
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

        # 3b. P1: Arabic ي/ك/ى or Arabic-Indic digits ٠-٩ in Persian UI text
        if RE_ARABIC_FA_CHAR.search(line) and not is_css:
            findings.append({
                "severity": "P1",
                "rule": "FA-ARABIC-CHAR",
                "file": rel,
                "line": idx,
                "message": "Uses Arabic ي/ك/ى or Arabic-Indic digits (٠-٩) instead of Persian ی/ک and ۰-۹.",
                "fix": "Replace Arabic ي/ك/ى with Persian ی/ک and convert digits to Persian ۰-۹.",
            })

        # 3c. P2: Latin punctuation (, ; ?) inside Persian prose
        if RE_FA_LATIN_PUNCT.search(line) and not is_css:
            findings.append({
                "severity": "P2",
                "rule": "FA-PUNCT",
                "file": rel,
                "line": idx,
                "message": "Uses Latin punctuation (, ; ?) inside Persian UI text.",
                "fix": "Use Persian punctuation (، ؛ ؟) instead of Latin , ; ?.",
            })

        # 3d. P2: Bureaucratic / AI-sounding Persian phrasing in UI copy
        if RE_FA_AI_PROSE.search(line) and not is_css:
            findings.append({
                "severity": "P2",
                "rule": "FA-AI-PROSE",
                "file": rel,
                "line": idx,
                "message": "Uses stiff bureaucratic/AI-sounding Persian phrasing (e.g., می‌باشد / لازم به ذکر است).",
                "fix": "Use natural, concise Persian UI microcopy (e.g., است instead of می‌باشد; drop filler phrases).",
            })

        # 3e. P2: flex-row-reverse double-flip risk in RTL
        if RE_ROW_REVERSE.search(line):
            findings.append({
                "severity": "P2",
                "rule": "RTL-DOUBLE-FLIP",
                "file": rel,
                "line": idx,
                "message": "Uses row-reverse (dir=\"rtl\" already mirrors flex rows and row-reverse often causes a double-flip).",
                "fix": "Use standard flex-row and let dir=\"rtl\" mirror naturally unless deliberate visual reversal is required.",
            })

        # 4. P1: Motion — transition: all / transition-all
        if RE_TRANSITION_ALL.search(line):
            findings.append({
                "severity": "P1",
                "rule": "MOTION-ALL",
                "file": rel,
                "line": idx,
                "message": "Uses transition: all / transition-all (animates unintended properties and hurts frame rate).",
                "fix": "List explicit compositor-friendly properties (e.g., transition-[transform,opacity] or transition-colors).",
            })

        # 5. P1: Motion — scale(0) / scale-0
        if RE_SCALE_ZERO.search(line):
            findings.append({
                "severity": "P1",
                "rule": "MOTION-SCALE-ZERO",
                "file": rel,
                "line": idx,
                "message": "Scales element from 0 (feels unnatural on popovers/modals).",
                "fix": "Start from scale(0.95) or scale-95 paired with opacity: 0 and a trigger-matched transform-origin.",
            })

        # 6. P1: Motion — animating layout properties in CSS
        if RE_LAYOUT_TRANSITION.search(line):
            findings.append({
                "severity": "P1",
                "rule": "MOTION-LAYOUT",
                "file": rel,
                "line": idx,
                "message": "Transitions layout-triggering CSS properties (width/height/top/left/margin/padding).",
                "fix": "Animate compositor-only transform/opacity, or use grid-template-rows: 0fr -> 1fr for smooth height reveals.",
            })

        # 7. P2: Motion — ease-in on UI transitions
        if RE_EASE_IN_ONLY.search(line) and ("transition" in line.lower() or "animate" in line.lower() or "duration" in line.lower() or is_css):
            findings.append({
                "severity": "P2",
                "rule": "MOTION-EASE-IN",
                "file": rel,
                "line": idx,
                "message": "Uses ease-in timing (starts slow and feels sluggish for entering UI elements).",
                "fix": "Use ease-out or cubic-bezier(0.25, 1, 0.5, 1) for entrances and interactive feedback.",
            })

    # Multi-line tag checks (HTML / JSX / TSX / Vue / Svelte / Razor)
    if not is_css:
        # 8. P1: email/tel/url <input> missing dir="ltr" (supports multi-line tags)
        for m in RE_INPUT_TAG.finditer(text):
            tag = m.group(0)
            if RE_INPUT_LTR_TYPE.search(tag) and not RE_DIR_LTR.search(tag):
                findings.append({
                    "severity": "P1",
                    "rule": "BIDI-INPUT",
                    "file": rel,
                    "line": _line_number_at(text, m.start()),
                    "message": 'Technical input (email/tel/url) is missing dir="ltr" isolation.',
                    "fix": 'Add dir="ltr" to prevent cursor and punctuation jumps in RTL layouts.',
                })

        # 9. P1: <img> missing alt attribute (supports multi-line tags)
        for m in RE_IMG_TAG.finditer(text):
            tag = m.group(0)
            if not RE_ALT_ATTR.search(tag):
                findings.append({
                    "severity": "P1",
                    "rule": "A11Y-IMG",
                    "file": rel,
                    "line": _line_number_at(text, m.start()),
                    "message": "<img> element is missing an alt attribute.",
                    "fix": 'Add descriptive alt="..." (or alt="" for purely decorative images).',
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
    parser = argparse.ArgumentParser(description="Static RTL, BiDi, WCAG 2.2 AA & Motion UI Auditor")
    parser.add_argument("target", nargs="?", default=".", help="File or directory to scan (default: .)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 2

    file_count, findings = scan_path(target)

    if args.json:
        print(
            json.dumps(
                {"target": str(target), "files_scanned": file_count, "count": len(findings), "findings": findings},
                indent=2,
                ensure_ascii=False,
            )
        )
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
