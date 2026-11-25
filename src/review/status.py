"""Print review progress per part and list units still missing results."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", action="store_true", help="report on the chapter-level manifest")
    args = ap.parse_args()
    mpath = OUT / ("manifest_chapter.json" if args.chapter else "manifest.json")
    uroot = OUT / ("units_ch" if args.chapter else "units")
    manifest = json.loads(mpath.read_text(encoding="utf-8"))
    parts: dict[str, dict] = {}
    for u in manifest:
        p = parts.setdefault(u["part_id"], {"units": 0, "done": 0, "missing": []})
        p["units"] += 1
        d = uroot / u["part_id"] / u["chapter"]
        ok = (d / f"{u['unit_id']}__grammar.json").exists() and (d / f"{u['unit_id']}__terms.json").exists()
        if ok:
            p["done"] += 1
        else:
            p["missing"].append(u["unit_id"])
    total = {"units": 0, "done": 0}
    for pid in sorted(parts):
        p = parts[pid]
        total["units"] += p["units"]
        total["done"] += p["done"]
        print(f"{pid}: {p['done']}/{p['units']} units complete; missing={len(p['missing'])}")
        if p["missing"] and len(p["missing"]) <= 12:
            print("  " + " ".join(p["missing"]))
    print(f"TOTAL: {total['done']}/{total['units']}")


if __name__ == "__main__":
    main()
