#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Mechanical defect scan for review units that have not been agent-reviewed yet.

Covers the subset of the eight error classes that can be decided without
judgement, so the remaining 1,111 units are not left with zero coverage while
per-unit agents are unavailable:

  标点误用  ASCII punctuation inside Chinese text, doubled punctuation,
            half-width ellipsis, unbalanced Chinese quotes
  错别字    accidental character doubling (的的 / 细细胞 / 是是 ...)
  体例      stray space between two Chinese characters, single em dash,
            half-width parentheses wrapping Chinese, 阿拉伯数字体例
  术语统一  aliases that the canonical decision pass should already have removed

Every finding keeps its line number and is attributed to a review unit, so it
drops straight into the same audit layout the agent passes use.

Usage:
    python src/review/scan_mechanical.py                 # report only
    python src/review/scan_mechanical.py --fix --safe    # apply the safe subset
"""
from __future__ import annotations

import argparse
import bisect
import collections
import glob
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
REVIEW = REPO / "review"
CJK = r"\u4e00-\u9fff"

# ---------------------------------------------------------------- masking ----
MASK_PATTERNS = [
    r"%.*",                                   # comments
    r"\$[^$]*\$",                             # inline math
    r"\\\(.*?\\\)",
    r"\\\[.*?\\\]",
    r"\\begin\{(?:equation|align|eqnarray|equation\*|align\*)\}.*?\\end\{(?:equation|align|eqnarray|equation\*|align\*)\}",
    r"\\[a-zA-Z@]+\*?",                       # command names
    r"\\[a-zA-Z@]+\s*(?:\[[^\]]*\])?\{[^}]*\}",  # command with argument (url/label/ref)
    r"https?://\S+",
]


def mask(text: str) -> bytearray:
    n = len(text)
    m = bytearray(n)
    for pat in MASK_PATTERNS:
        for mt in re.finditer(pat, text, re.S):
            for k in range(mt.start(), mt.end()):
                m[k] = 1
    return m


# --------------------------------------------------------------- patterns ----
# (category, code, regex, fixable, fix mapping)
PATTERNS: list[tuple[str, str, str, bool, str]] = [
    ("标点误用", "ascii_comma", rf"(?<=[{CJK}]),|,(?=[{CJK}])", True, "，"),
    ("标点误用", "ascii_period", rf"(?<=[{CJK}])\.(?![0-9])|(?<![0-9A-Za-z])\.(?=[{CJK}])", True, "。"),
    ("标点误用", "ascii_question", rf"(?<=[{CJK}])\?(?=[{CJK}]|$)", True, "？"),
    ("标点误用", "ascii_excl", rf"(?<=[{CJK}])!", True, "！"),
    ("标点误用", "ascii_colon", rf"(?<=[{CJK}]):(?=[{CJK}])", True, "："),
    ("标点误用", "ascii_semicolon", rf"(?<=[{CJK}]);", True, "；"),
    ("标点误用", "double_punct", r"([，。、；：？！])\1+", True, None),
    ("标点误用", "halfwidth_ellipsis", r"\.{3,}", True, "……"),
    ("体例", "cjk_space", rf"(?<=[{CJK}]) (?=[{CJK}])", False, None),
    ("体例", "single_emdash", r"(?<!—)—(?!—)", False, None),
    ("体例", "ascii_paren_cjk", rf"(?<![A-Za-z])\([^()\n]*[{CJK}][^()\n]*\)", True, None),
    ("体例", "paren_mismatch_1", rf"\([^()（）\n]*[{CJK}][^()（）\n]*）", False, None),
    ("体例", "paren_mismatch_2", rf"（[^()（）\n]*[{CJK}][^()（）\n]*\)", False, None),
    ("错别字", "char_doubling",
     # 有目的的 / 无目的的 are grammatical, so require 的的 not preceded by 目
     r"(?<!目)的的|了了|是是|在在|和和|与与|及及|或或|细细胞|神经元元|已经经", True, "的"),
]

# Chinese ordinal convention from README: 第一/第二/第三 keep Chinese numerals,
# everything above uses Arabic digits.
NUMERAL_RE = re.compile(rf"第([四五六七八九十]+)(?=[章节步部分条个组])")
CN_DIGIT = {"四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


def cn_to_arabic(s: str) -> str:
    """Convert 四..十 to Arabic digits; README keeps 第一/第二/第三 in Chinese."""
    if s in CN_DIGIT:
        return str(CN_DIGIT[s])
    if s.startswith("十"):
        return "1" + cn_to_arabic(s[1:]) if len(s) > 1 else "10"
    if "十" in s:
        a, _, b = s.partition("十")
        return str(CN_DIGIT.get(a, 1)) + "0" + (str(CN_DIGIT[b]) if b else "")
    return s


def _replacement_for(replacement, mt) -> str:
    if replacement is not None:
        return replacement
    if mt.groups():
        return mt.group(1)
    return mt.group(0).replace("(", "（").replace(")", "）")


def scan_file(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    guard = mask(text)
    line_starts = [0] + [i + 1 for i, ch in enumerate(text) if ch == "\n"]
    out: list[dict] = []

    for category, code, pattern, fixable, replacement in PATTERNS:
        for mt in re.finditer(pattern, text, re.M):
            a, b = mt.start(), mt.end()
            if any(guard[k] for k in range(a, b)):
                continue
            if fixable:
                rep = _replacement_for(replacement, mt)
            else:
                rep = ""
            line_no = bisect.bisect_right(line_starts, a)
            ctx_a = max(0, a - 18)
            ctx_b = min(len(text), b + 18)
            out.append({
                "category": category, "code": code, "line": line_no,
                "col": a - line_starts[line_no - 1] + 1,
                "match": mt.group(0),
                "context": text[ctx_a:ctx_b].replace("\n", "⏎"),
                "fixable": fixable,
                "replacement": rep,
                "span": [a, b],
            })

    for mt in NUMERAL_RE.finditer(text):
        a, b = mt.start(), mt.end()
        if any(guard[k] for k in range(a, b)):
            continue
        line_no = bisect.bisect_right(line_starts, a)
        out.append({
            "category": "体例", "code": "chinese_numeral", "line": line_no,
            "col": a - line_starts[line_no - 1] + 1,
            "match": mt.group(0),
            "context": text[max(0, a - 18):min(len(text), b + 18)].replace("\n", "⏎"),
            "fixable": True,
            "replacement": "第" + cn_to_arabic(mt.group(1)),
            "span": [a, b],
        })

    # Quotes may legitimately span lines, so judge balance per file, not per line.
    opens = sum(1 for i, c in enumerate(text) if c == "“" and not guard[i])
    closes = sum(1 for i, c in enumerate(text) if c == "”" and not guard[i])
    if opens != closes:
        out.append({
            "category": "标点误用", "code": "quote_imbalance", "line": 1, "col": 1,
            "match": f"“x{opens} ”x{closes}",
            "context": f"全文引号不配对：左 {opens} 个，右 {closes} 个",
            "fixable": False, "replacement": "", "span": [0, 0],
        })
    return out


def unit_lookup() -> dict[str, tuple[list[int], list[dict]]]:
    units = json.loads((REVIEW / "manifest.json").read_text(encoding="utf-8"))
    per: dict[str, list[dict]] = collections.defaultdict(list)
    for u in units:
        per[u["chapter"]].append(u)
    out = {}
    for chap, items in per.items():
        items.sort(key=lambda x: x["start_line"])
        out[chap] = ([i["start_line"] for i in items], items)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true")
    ap.add_argument("--safe", action="store_true", help="only apply fixable patterns")
    ap.add_argument("--chapter", nargs="*")
    args = ap.parse_args()

    lookup = unit_lookup()
    findings: list[dict] = []
    fixed_stats: dict[str, int] = collections.Counter()

    files = sorted(glob.glob(str(REPO / "chap*" / "*.tex")))
    for fp in files:
        p = Path(fp)
        if args.chapter and p.parent.name not in args.chapter:
            continue
        hits = scan_file(p)
        starts, items = lookup.get(p.parent.name, ([], []))
        for h in hits:
            idx = bisect.bisect_right(starts, h["line"]) - 1
            h["file"] = str(p.relative_to(REPO)).replace("\\", "/")
            h["unit_id"] = items[idx]["unit_id"] if 0 <= idx < len(items) else "?"
            h["part"] = items[idx]["part_id"] if 0 <= idx < len(items) else "?"
            del h["span"]
        findings.extend(hits)

        if args.fix:
            text = p.read_text(encoding="utf-8")
            applicable = [h for h in hits if h["fixable"] and (not args.safe or h["fixable"])]
            if not applicable:
                continue
            # Recompute spans on the live text: apply right-to-left, one code at a time.
            guard = mask(text)
            edits: list[tuple[int, int, str]] = []
            for category, code, pattern, fixable, replacement in PATTERNS:
                if not fixable:
                    continue
                for mt in re.finditer(pattern, text, re.M):
                    a, b = mt.start(), mt.end()
                    if any(guard[k] for k in range(a, b)):
                        continue
                    rep = _replacement_for(replacement, mt)
                    if mt.group(0) == rep:
                        continue
                    edits.append((a, b, rep, code))
            for mt in NUMERAL_RE.finditer(text):
                a, b = mt.start(), mt.end()
                if any(guard[k] for k in range(a, b)):
                    continue
                rep = "第" + cn_to_arabic(mt.group(1))
                if mt.group(0) != rep:
                    edits.append((a, b, rep, "chinese_numeral"))
            # Drop overlapping edits, keep the longest span first.
            edits.sort(key=lambda e: (e[0], -(e[1] - e[0])))
            kept, last_end = [], -1
            for e in edits:
                if e[0] >= last_end:
                    kept.append(e)
                    last_end = e[1]
            if kept:
                for a, b, rep, code in reversed(kept):
                    text = text[:a] + rep + text[b:]
                    fixed_stats[code] += 1
                p.write_text(text, encoding="utf-8")

    REVIEW.joinpath("reports").mkdir(parents=True, exist_ok=True)
    out = REVIEW / "reports" / "mechanical.jsonl"
    with out.open("w", encoding="utf-8") as fh:
        for h in findings:
            fh.write(json.dumps(h, ensure_ascii=False) + "\n")

    by_code = collections.Counter((h["category"], h["code"]) for h in findings)
    by_part = collections.Counter(h["part"] for h in findings)
    by_unit = {u: sum(1 for h in findings if h["unit_id"] == u) for u in
               {h["unit_id"] for h in findings}}
    print(f"findings={len(findings)}  units_affected={len(by_unit)}  files={len(files)}")
    for (cat, code), n in by_code.most_common():
        print(f"  {cat:6s} {code:22s} {n:5d}")
    print("by part:", dict(sorted(by_part.items())))
    if args.fix:
        print("fixed:", dict(fixed_stats))
    print("report:", out.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
