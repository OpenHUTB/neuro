"""Locate non-ASCII typographic characters that appear OUTSIDE math mode.

XeLaTeX renders text-mode glyphs with the text font; if the CJK/latin text font
lacks a glyph (e.g. U+2032 PRIME, U+2212 MINUS SIGN, U+2013 EN DASH) the PDF
shows a blank.  Characters inside $...$ / $$...$$ / \\(...\\) / \\[...\\] are
handled by the math font and are not reported.

Usage:  python review/tools/find_textmode_glyphs.py <tex-root>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SUSPECTS = {
    "\u2013": "EN DASH",
    "\u2014": "EM DASH",
    "\u2212": "MINUS SIGN",
    "\u2032": "PRIME",
    "\u2033": "DOUBLE PRIME",
    "\u2160": "ROMAN NUMERAL ONE",
    "\u2161": "ROMAN NUMERAL TWO",
    "\u2162": "ROMAN NUMERAL THREE",
    "\u2163": "ROMAN NUMERAL FOUR",
    "\u2164": "ROMAN NUMERAL FIVE",
    "\u2165": "ROMAN NUMERAL SIX",
    "\u2166": "ROMAN NUMERAL SEVEN",
    "\u223c": "TILDE OPERATOR",
    "\u223c ": "TILDE OPERATOR",
    "\u00d7": "MULTIPLICATION SIGN",
    "\u00b1": "PLUS-MINUS SIGN",
    "\u2264": "LESS-THAN OR EQUAL",
    "\u2265": "GREATER-THAN OR EQUAL",
    "\u2248": "ALMOST EQUAL",
    "\u2192": "RIGHTWARDS ARROW",
    "\u00b0": "DEGREE SIGN",
    "\u00b5": "MICRO SIGN",
}

# math delimiters to blank out before scanning
MATH_RE = re.compile(
    r"\$\$.*?\$\$"          # display math
    r"|\$[^$]*?\$"          # inline math
    r"|\\\[.*?\\\]"         # \[ ... \]
    r"|\\\(.*?\\\)",        # \( ... \)
    re.S,
)


def scan(path: Path) -> list[tuple[int, str, str, str]]:
    hits: list[tuple[int, str, str, str]] = []
    raw = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(raw.splitlines(), 1):
        # skip pure-comment lines
        stripped = line.lstrip()
        if stripped.startswith("%"):
            continue
        clean = MATH_RE.sub(lambda m: " " * len(m.group(0)), line)
        # verbatim-ish environments are fine to report; they still fail to render
        for ch, name in SUSPECTS.items():
            if ch in clean:
                for _ in range(clean.count(ch)):
                    hits.append((lineno, ch, name, line.strip()[:110]))
    return hits


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    files = sorted(root.glob("chap*/*.tex")) + sorted(root.glob("chap0/*.tex"))
    total = 0
    per_char: dict[str, int] = {}
    for f in files:
        hits = scan(f)
        if not hits:
            continue
        print(f"\n### {f.relative_to(root)}")
        for lineno, ch, name, ctx in hits:
            print(f"  L{lineno:<5} {ch!r} {name:<22} {ctx}")
        total += len(hits)
        for _, ch, _, _ in hits:
            per_char[ch] = per_char.get(ch, 0) + 1
    print(f"\n=== TOTAL text-mode suspect glyphs: {total} ===")
    for ch, n in sorted(per_char.items(), key=lambda kv: -kv[1]):
        print(f"  {ch!r} {SUSPECTS.get(ch, '?'):<24} {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
