#!/usr/bin/env python3
"""
Zero-dependency validator for Liquid Study HTML single-file outputs.

Usage:
  python skills/liquid-study-html/scripts/validate_html.py path/to/chapter.html
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class StructureAuditor(HTMLParser):
    """Lightweight HTML structure, link, and feature auditor."""

    VOID_TAGS = {
        "area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.external_local_refs: list[str] = []
        self.svg_count = 0
        self.svg_without_label = 0
        self.details_count = 0
        self.section_count = 0
        self.has_color_scheme_meta = False
        self.has_main = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = dict(attrs)

        if t not in self.VOID_TAGS:
            self.stack.append(t)

        if t == "meta" and attr_map.get("name") == "color-scheme":
            self.has_color_scheme_meta = True
        elif t == "main":
            self.has_main = True
        elif t == "details":
            self.details_count += 1
        elif t == "section":
            self.section_count += 1
        elif t == "svg":
            self.svg_count += 1
            if not (attr_map.get("aria-label") or attr_map.get("aria-hidden") == "true"):
                self.svg_without_label += 1

        if t in {"script", "link", "img"}:
            ref = attr_map.get("src") or attr_map.get("href") or ""
            if ref and not ref.startswith(("http://", "https://", "data:", "#", "mailto:")):
                self.external_local_refs.append(f"<{t}> -> {ref}")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self.VOID_TAGS:
            return
        if t in self.stack:
            while self.stack:
                top = self.stack.pop()
                if top == t:
                    break
        else:
            self.warnings.append(f"Stray closing tag </{t}>")


def audit_html(path: Path) -> tuple[list[str], list[str], dict[str, object]]:
    text = path.read_text(encoding="utf-8")
    auditor = StructureAuditor()
    auditor.feed(text)

    errors = list(auditor.errors)
    warnings = list(auditor.warnings)

    if auditor.external_local_refs:
        errors.append(
            "Non-self-contained local references detected: "
            + ", ".join(auditor.external_local_refs[:5])
        )

    if not auditor.has_color_scheme_meta:
        warnings.append('Missing <meta name="color-scheme" content="light dark"> for zero-FOUC theming.')

    if not auditor.has_main:
        warnings.append("Missing semantic <main> landmark.")

    if auditor.details_count == 0:
        warnings.append("No <details> Exam Vaults found (recommended for formal depth without clutter).")

    if auditor.svg_count == 0:
        warnings.append("No inline <svg> diagrams found; add visual mechanism diagrams for dual coding.")
    elif auditor.svg_without_label > 0:
        warnings.append(
            f"{auditor.svg_without_label} <svg> element(s) lack aria-label or aria-hidden='true'."
        )

    # Liquid glass & motion checks
    if "backdrop-filter" not in text:
        errors.append("Missing backdrop-filter CSS for Liquid Glass surfaces.")

    if "prefers-reduced-motion" not in text:
        errors.append("Missing @media (prefers-reduced-motion: reduce) accessibility guard.")

    # Anti-AI-slop & placeholder checks
    forbidden_patterns = [
        (r"\bLorem ipsum\b", "Placeholder 'Lorem ipsum' text found"),
        (r"\bTODO\b|\bTBD\b|\[insert\b", "Unfinished placeholder marker (TODO/TBD/[insert) found"),
        (r"#667eea.*#764ba2", "Generic purple-on-white AI-slop gradient (#667eea -> #764ba2) detected"),
    ]
    for pat, msg in forbidden_patterns:
        if re.search(pat, text, re.IGNORECASE | re.DOTALL):
            errors.append(msg)

    # JavaScript brace sanity check inside inline <script> blocks
    scripts = re.findall(r"<script\b[^>]*>(.*?)</script>", text, re.IGNORECASE | re.DOTALL)
    if not scripts:
        errors.append("No inline <script> interactivity found.")
    for idx, block in enumerate(scripts, 1):
        # Quick heuristic ignoring regex/strings when balanced check isn't trivial: check empty or truncated
        if block.strip().endswith(("...", "// TODO")):
            errors.append(f"Inline <script> #{idx} appears truncated.")

    # Interactive features check
    lower = text.lower()
    feature_checks = {
        "search": "search" in lower or "filter" in lower,
        "flashcard": "flashcard" in lower or "flip" in lower,
        "quiz": "quiz" in lower,
        "present_mode": "present" in lower or "slide" in lower,
    }
    missing_features = [k for k, ok in feature_checks.items() if not ok]
    if missing_features:
        warnings.append("Missing recommended interactive widgets: " + ", ".join(missing_features))

    stats = {
        "bytes": len(text.encode("utf-8")),
        "sections": auditor.section_count,
        "svgs": auditor.svg_count,
        "details_vaults": auditor.details_count,
        "scripts": len(scripts),
    }
    return errors, warnings, stats


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python validate_html.py <file.html>", file=sys.stderr)
        return 2

    target = Path(sys.argv[1])
    if not target.is_file():
        print(f"ERROR: File not found: {target}", file=sys.stderr)
        return 2

    errors, warnings, stats = audit_html(target)
    print(f"Audited: {target}")
    print(
        f"Stats: {stats['bytes']:,} bytes | {stats['sections']} sections | "
        f"{stats['svgs']} inline SVGs | {stats['details_vaults']} Exam Vaults | "
        f"{stats['scripts']} inline script(s)"
    )

    for w in warnings:
        print(f"  [WARN] {w}")
    for e in errors:
        print(f"  [FAIL] {e}")

    if errors:
        print(f"Result: FAILED ({len(errors)} error(s), {len(warnings)} warning(s))")
        return 1

    print(f"Result: PASSED (0 errors, {len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
