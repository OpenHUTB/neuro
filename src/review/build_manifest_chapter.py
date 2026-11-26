"""Build a chapter-granularity manifest (v2).

One review unit per chapter (64 units) instead of per section/subsection.
The glossary (chap0/preface.tex) is split into 3 contiguous units as requested.

Writes:
  review/manifest_chapter.json
  review/parts_chapter.json
  review/stats_chapter.json
  review/sections_ch/<part>/<chap>/<unit>.tex   (payload snapshots)
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

from build_manifest import (NEURO, OUT, PART_RANGES, PART_TITLES, brace_arg,
                            part_of, protected)

# Optional suffix lets a later review round rebuild the manifest against the
# CURRENT source state without overwriting the earlier round's snapshot.
SUFFIX = sys.argv[1] if len(sys.argv) > 1 else ""

SECTIONS = OUT / f"sections_ch{SUFFIX}"
MANIFEST = OUT / f"manifest_chapter{SUFFIX}.json"
GLOSSARY_SPLITS = 3


def add_unit(units: list[dict], *, unit_id: str, part_id: str, chapter: str,
             chapter_title: str, level: str, heading: str,
             lines: list[str], start: int, end: int) -> None:
    payload = "".join(lines)
    target = SECTIONS / part_id / chapter / f"{unit_id}.tex"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8", newline="")
    units.append({
        "unit_id": unit_id, "part_id": part_id,
        "part_title": PART_TITLES[part_id], "chapter": chapter,
        "chapter_title": chapter_title, "level": level, "heading": heading,
        "start_line": start, "end_line": end,
        "payload": payload, "n_lines": len(lines),
        "protected_ranges": protected(lines, [], start, end),
        "sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
        "section_file": str(target.relative_to(NEURO)),
    })


def chapter_title_of(lines: list[str], fallback: str) -> str:
    for line in lines:
        if line.lstrip().startswith("\\chapter{"):
            return brace_arg(line, line.index("\\chapter{") + len("\\chapter"))
    return fallback


def process_chapter(ch_no: int, units: list[dict]) -> str:
    chapter = f"chap{ch_no:02d}"
    path = NEURO / chapter / f"{chapter}.tex"
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    title = chapter_title_of(lines, chapter)
    add_unit(units, unit_id=f"ch{ch_no:02d}_all", part_id=part_of(ch_no),
             chapter=chapter, chapter_title=title, level="chapter",
             heading=title, lines=lines, start=1, end=len(lines))
    return title


def process_glossary(units: list[dict], splits: int = GLOSSARY_SPLITS) -> int:
    path = NEURO / "chap0" / "preface.tex"
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    total = len(lines)
    # candidate split points: end of a complete table row
    cands = [i + 1 for i, l in enumerate(lines)
             if "&&" in l and l.rstrip().endswith("\\\\")]
    cuts: list[int] = []
    for k in range(1, splits):
        target = total * k / splits
        best = min(cands, key=lambda i: abs(i - target))
        while best in cuts or any(abs(best - c) < 40 for c in cuts) or best <= 0:
            nxt = [c for c in cands if c > best]
            if not nxt:
                break
            best = nxt[0]
        cuts.append(best)
    cuts = sorted(set(cuts))
    bounds = [0] + cuts + [total]
    for n in range(len(bounds) - 1):
        a, b = bounds[n], bounds[n + 1]
        add_unit(units, unit_id=f"ch00_gp{n + 1}", part_id="P00", chapter="chap0",
                 chapter_title="专用名词中英对照表", level="glossary",
                 heading=f"术语表（第 {n + 1}/{len(bounds) - 1} 段）",
                 lines=lines[a:b], start=a + 1, end=b)
    return len(bounds) - 1


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    SECTIONS.mkdir(parents=True, exist_ok=True)
    units: list[dict] = []
    titles = {f"chap{i:02d}": process_chapter(i, units) for i in range(1, 65)}
    n_gloss = process_glossary(units)
    MANIFEST.write_text(json.dumps(units, ensure_ascii=False, indent=1), encoding="utf-8")

    parts = {"P00": {"title": PART_TITLES["P00"], "chapters": ["chap0"],
                     "units": [u["unit_id"] for u in units if u["part_id"] == "P00"]}}
    for pid, lo, hi in PART_RANGES:
        parts[pid] = {"title": PART_TITLES[pid],
                      "chapters": [f"chap{i:02d}" for i in range(lo, hi + 1)],
                      "units": [u["unit_id"] for u in units if u["part_id"] == pid]}
    (OUT / f"parts_chapter{SUFFIX}.json").write_text(
        json.dumps(parts, ensure_ascii=False, indent=1), encoding="utf-8")

    stats = {
        "units_total": len(units),
        "glossary_units": n_gloss,
        "chapter_units": len(units) - n_gloss,
        "by_part": {pid: len(v["units"]) for pid, v in parts.items()},
        "token_total": None,
        "chapter_titles": titles,
    }
    (OUT / f"stats_chapter{SUFFIX}.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "chapter_titles"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
