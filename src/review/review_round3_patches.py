"""Consolidated QA view for round-3 grammar patches.

Prints every proposed patch with its source line, and flags cases that need
human scrutiny (term-translation claims, low confidence, duplicate line hits).
Never modifies source files.

Usage:  python src/review/review_round3_patches.py [--only suspicious]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
UNITS = OUT / "units_ch_r3"
MANIFEST = OUT / "manifest_chapter_r3.json"
CATEGORIES = {"错别字", "成分残缺", "搭配不当", "语序不当", "句式杂糅",
              "指代不明", "标点误用", "术语翻译错误"}


def main() -> int:
    only = "suspicious" in sys.argv
    manifest = {u["unit_id"]: u for u in json.loads(MANIFEST.read_text(encoding="utf-8"))}
    files = sorted(UNITS.rglob("*__grammar.json"))
    total = 0
    by_cat: dict[str, int] = {}
    print(f"unit JSON files: {len(files)} / {len(manifest)}\n")
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        uid = d["unit_id"]
        u = manifest[uid]
        rel = ("chap0/preface.tex" if u["chapter"] == "chap0"
               else f"{u['chapter']}/{u['chapter']}.tex")
        lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        for p in d.get("patches", []):
            total += 1
            cat = p.get("category", "?")
            by_cat[cat] = by_cat.get(cat, 0) + 1
            n = int(p["line_start"])
            src = lines[n - 1] if 0 < n <= len(lines) else "<OUT OF RANGE>"
            uniq = src.count(str(p.get("original", "")))
            inrange = u["start_line"] <= n <= u["end_line"]
            suspicious = (cat == "术语翻译错误" or uniq != 1 or not inrange
                          or float(p.get("confidence", 1)) < 0.75)
            if only and not suspicious:
                continue
            mark = " !!" if suspicious else "   "
            print(f"{mark}{uid:12} L{n:<5} [{cat}] conf={p.get('confidence')} "
                  f"uniq={uniq} inrange={inrange}")
            print(f"      - {p.get('original')}")
            print(f"      + {p.get('replacement')}")
            if p.get("basis"):
                print(f"      basis: {p['basis'][:160]}")
    print(f"\ntotal patches: {total}")
    for c, n in sorted(by_cat.items(), key=lambda kv: -kv[1]):
        print(f"  {c}: {n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
