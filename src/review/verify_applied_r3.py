"""Verify a merged round: for each unit patch, is `original` gone from its line?

Reports leftovers grouped by cause: quarantined (expected), or genuinely unapplied.
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
UNITS = OUT / "units_ch_r3"


def main() -> None:
    manifest = json.loads((OUT / "manifest_chapter_r3.json").read_text(encoding="utf-8"))
    by_uid = {u["unit_id"]: u for u in manifest}

    quarantined = set()
    qpath = OUT / "audit" / "quarantined_r3.jsonl"
    if qpath.exists():
        for line in qpath.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                quarantined.add((r.get("unit_id"), r.get("line_start"), str(r.get("original"))))

    stats = collections.Counter()
    leftovers: list[tuple] = []

    for f in sorted(UNITS.rglob("*__grammar.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        uid = d["unit_id"]
        u = by_uid[uid]
        ch = u["chapter"]
        # Match merge_patches.py resolution: absolute line numbers into the live file.
        rel = "chap0/preface.tex" if ch == "chap0" else f"{ch}/{ch}.tex"
        src = ROOT / rel
        lines = src.read_text(encoding="utf-8").splitlines()
        for p in d.get("patches", []):
            ln = p["line_start"]
            o = p["original"]
            r = p["replacement"]
            if ln - 1 >= len(lines):
                stats["out_of_range"] += 1
                continue
            line = lines[ln - 1]
            still = o in line
            now = r in line
            if not still and now:
                stats["applied"] += 1
            elif still and now:
                stats["ambiguous_both"] += 1
                leftovers.append((uid, ln, "both", o[:50]))
            elif still:
                if (uid, ln, o) in quarantined:
                    stats["quarantined_expected"] += 1
                else:
                    stats["NOT_APPLIED"] += 1
                    leftovers.append((uid, ln, "leftover", o[:60]))
            else:
                stats["neither"] += 1
                leftovers.append((uid, ln, "neither", o[:50]))

    print(dict(stats))
    print(f"total {sum(stats.values())}")
    for row in leftovers[:40]:
        print(row)


if __name__ == "__main__":
    main()
