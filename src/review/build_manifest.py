"""Build the logical review-section manifest for the Chinese translation.

Reads every chapNN/chapNN.tex and chap0/preface.tex, partitions them into
overlap-free review units, writes review/manifest.json, parts.json, stats.json
and a physical .tex snippet for every unit under review/sections/.
Stdlib only. Read-only with respect to the source .tex files.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
NEURO = REPO
OUT = NEURO / "review"
SECTIONS = OUT / "sections"

PART_RANGES = [
    ("P01", 1, 6), ("P02", 7, 10), ("P03", 11, 16), ("P04", 17, 29),
    ("P05", 30, 39), ("P06", 40, 44), ("P07", 45, 51), ("P08", 52, 56),
    ("P09", 57, 64),
]
PART_TITLES = {
    "P00": "术语表与前言", "P01": "总论", "P02": "神经系统的细胞",
    "P03": "突触传递", "P04": "输入", "P05": "输出",
    "P06": "情绪、动机和内稳态的生物学", "P07": "行为的发育和出现",
    "P08": "学习、记忆、语言与认知", "P09": "神经系统疾病",
}
HEADING_RE = re.compile(r"^\s*\\(section|subsection)(\*?)\{")
ENV_RE = re.compile(r"^\s*\\(begin|end)\{([a-zA-Z*]+)\}")
# Only floats, tables and verbatim blocks are structurally off-limits.
PROTECTED_ENVS = {"figure", "figure*", "table", "table*", "tabular", "tabular*",
                  "longtable", "verbatim", "verbatim*", "lstlisting", "minted"}


def part_of(chapter: int) -> str:
    for pid, lo, hi in PART_RANGES:
        if lo <= chapter <= hi:
            return pid
    raise ValueError(chapter)


def brace_arg(line: str, start: int) -> str:
    """Return the argument of the brace opened at/after `start`."""
    i = line.find("{", start)
    if i < 0:
        return ""
    depth, out, esc = 0, [], False
    for ch in line[i:]:
        if esc:
            out.append(ch)
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == "{":
            depth += 1
            if depth > 1:
                out.append(ch)
        elif ch == "}":
            depth -= 1
            if depth == 0:
                break
            out.append(ch)
        else:
            out.append(ch)
    return "".join(out)


def protected(line_groups: list[str], file_lines: list[str], start: int, end: int) -> list[list[int]]:
    """1-based protected ranges: comments and complete float environments."""
    ranges: list[list[int]] = []
    open_at: dict[str, int] = {}
    for offset, raw in enumerate(line_groups):
        lineno = start + offset
        if raw.lstrip().startswith("%"):
            ranges.append([lineno, lineno])
        m = ENV_RE.match(raw)
        if m:
            kind, env = m.group(1), m.group(2)
            if env not in PROTECTED_ENVS:
                continue
            if kind == "begin":
                open_at.setdefault(env, lineno)
            elif env in open_at:
                begin = open_at.pop(env)
                if start <= begin and lineno <= end:
                    ranges.append([begin, lineno])
    # merge overlapping ranges
    ranges.sort()
    merged: list[list[int]] = []
    for a, b in ranges:
        if merged and a <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def add_unit(units: list[dict], *, unit_id: str, part_id: str, chapter: str,
             chapter_title: str, level: str, heading: str,
             lines: list[str], start: int, end: int) -> None:
    payload = "".join(lines)
    rel = Path(part_id) / chapter / f"{unit_id}.tex"
    target = SECTIONS / rel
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
        "section_file": str(target.relative_to(REPO)),
    })


def process_chapter(ch_no: int, units: list[dict]) -> str:
    chapter = f"chap{ch_no:02d}"
    path = NEURO / chapter / f"{chapter}.tex"
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    heads: list[tuple[int, str, str]] = []
    chapter_title = chapter
    for idx, line in enumerate(lines):
        if line.lstrip().startswith("\\chapter{"):
            chapter_title = brace_arg(line, line.index("\\chapter{") + len("\\chapter"))
        m = HEADING_RE.match(line)
        if m:
            heads.append((idx, m.group(1), brace_arg(line, m.end() - 1)))
    pid = part_of(ch_no)
    boundaries = [i for i, _, _ in heads]
    preamble_end = boundaries[0] if boundaries else len(lines)
    add_unit(units, unit_id=f"ch{ch_no:02d}_pre", part_id=pid, chapter=chapter,
             chapter_title=chapter_title, level="preamble", heading="（章首导言）",
             lines=lines[:preamble_end], start=1, end=preamble_end)
    sec_no = sub_no = 0
    for k, (idx, level, heading) in enumerate(heads):
        end = boundaries[k + 1] if k + 1 < len(boundaries) else len(lines)
        if level == "section":
            sec_no += 1
            sub_no = 0
            uid = f"ch{ch_no:02d}_s{sec_no:03d}"
        else:
            sub_no += 1
            uid = f"ch{ch_no:02d}_s{sec_no:03d}_ss{sub_no:03d}"
        add_unit(units, unit_id=uid, part_id=pid, chapter=chapter,
                 chapter_title=chapter_title, level=level, heading=heading,
                 lines=lines[idx:end], start=idx + 1, end=end)
    return chapter_title


def process_glossary(units: list[dict]) -> int:
    path = NEURO / "chap0" / "preface.tex"
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    chunks: list[list[str]] = []
    cur: list[str] = []
    for line in lines:
        cur.append(line)
        if line.rstrip().endswith("\\\\") or "&&" in line:
            if len(cur) >= 90:
                chunks.append(cur)
                cur = []
    if cur:
        chunks.append(cur)
    start = 1
    for n, chunk in enumerate(chunks, 1):
        add_unit(units, unit_id=f"ch00_g{n:03d}", part_id="P00", chapter="chap0",
                 chapter_title="专用名词中英对照表", level="glossary",
                 heading=f"术语表第 {n} 段", lines=chunk,
                 start=start, end=start + len(chunk) - 1)
        start += len(chunk)
    return len(chunks)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    SECTIONS.mkdir(parents=True, exist_ok=True)
    units: list[dict] = []
    chapter_titles = {f"chap{i:02d}": process_chapter(i, units) for i in range(1, 65)}
    n_glossary = process_glossary(units)
    (OUT / "manifest.json").write_text(
        json.dumps(units, ensure_ascii=False, indent=1), encoding="utf-8")
    parts: dict[str, dict] = {"P00": {"title": PART_TITLES["P00"],
                                      "chapters": ["chap0"],
                                      "units": [u["unit_id"] for u in units if u["part_id"] == "P00"]}}
    for pid, lo, hi in PART_RANGES:
        chapters = [f"chap{i:02d}" for i in range(lo, hi + 1)]
        parts[pid] = {"title": PART_TITLES[pid], "chapters": chapters,
                      "units": [u["unit_id"] for u in units if u["part_id"] == pid]}
    (OUT / "parts.json").write_text(
        json.dumps(parts, ensure_ascii=False, indent=1), encoding="utf-8")
    stats = {
        "units_total": len(units),
        "glossary_units": n_glossary,
        "chapter_units": len(units) - n_glossary,
        "by_part": {pid: len(v["units"]) for pid, v in parts.items()},
        "by_level": {lv: sum(1 for u in units if u["level"] == lv)
                     for lv in ("preamble", "section", "subsection", "glossary")},
        "chapter_titles": chapter_titles,
    }
    (OUT / "stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "chapter_titles"},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
