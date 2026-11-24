#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Apply the curated subset of book-wide terminology decisions (Task 3).

The raw output of global_terms.py mixes three different things:
  1. genuine term-variant conflicts that can be unified mechanically,
  2. meta/style rules that agents wrote into the "term" field by mistake
     (e.g. "人名体例：..." / "每句一行排版"), which have no string to replace,
  3. mutually contradictory pairs (04 vs 05 on 血氧水平依赖/BOLD).

This script encodes an explicit human verdict for every decision, so only (1)
is ever written to disk, and only under LaTeX-safe masking.

Usage:
    python src/review/apply_canonical.py --dry-run
    python src/review/apply_canonical.py
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "review" / "global"
AUDIT = REPO / "review" / "audit" / "canonical"

# decision index (1-based, matching canonical_decisions.json order) -> (verdict, reason)
#   apply                  plain orthographic/terminology unification, safe book-wide
#   apply_first_mention    only the first hit per chapter file (personal names)
#   apply_context          needs a negative lookbehind to avoid compounds
#   skip_conflict          contradicts another decision; needs a human call
#   skip_regression        applying it would make the term less precise
#   skip_meta              convention, not a term; nothing to replace
#   skip_absent            already unified / not present in any chapter body
VERDICTS: dict[int, tuple[str, str]] = {
    1: ("skip_absent", "0 处出现；缩写体例由 README『尽量不用英文缩写』统辖"),
    2: ("skip_absent", "0 处出现"),
    3: ("skip_absent", "0 处出现"),
    4: ("skip_conflict", "与 #05 反向冲突；英文缩写去留应由体例决定，不能双向机械替换"),
    5: ("skip_conflict", "若执行会把『血氧水平依赖』50 处全部改写为带 BOLD 的形式，违反 README 少用缩写"),
    6: ("apply_first_mention", "人名：每章首次出现用全名『查尔斯·谢灵顿』，其后沿用姓氏"),
    7: ("apply", "conductive component 统一为『传导组件』"),
    8: ("apply", "connectional specificity 统一为『连接特异性』"),
    9: ("skip_absent", "0 处出现"),
    10: ("skip_absent", "0 处出现"),
    11: ("apply", "CHANGELOG.md 已定『发射频率→激活率』，放电率属遗漏项，须并入"),
    12: ("skip_meta", "记录的是缩写使用体例，不是术语"),
    13: ("skip_absent", "0 处出现"),
    14: ("skip_absent", "0 处出现"),
    15: ("apply", "glial cell 统一为『胶质细胞』，去掉『神经』冗余前缀"),
    16: ("skip_absent", "0 处出现；括号内『速度慢』是注释不是译名"),
    17: ("skip_meta", "人名排版体例，已见 README 约定"),
    18: ("skip_regression", "『轴突起始段』比术语表的『起始段』更精确，改为后者属回退"),
    19: ("skip_meta", "\\textit{} 体例，README 已约定"),
    20: ("skip_absent", "0 处出现"),
    21: ("skip_meta", "记录的是并用规则，不是术语"),
    22: ("apply", "郎飞结 正字（朗→郎）"),
    23: ("skip_meta", "『每句一行』已见 README 约定"),
    24: ("skip_absent", "0 处出现"),
    25: ("apply", "primary somatosensory cortex 统一为『初级体感皮层』"),
    26: ("skip_absent", "0 处出现"),
    27: ("apply", "somatosensory system 统一为『躯体感觉系统』"),
    28: ("apply", "stretch receptor 统一为『牵张感受器』"),
    29: ("apply_context", "subiculum 统一为『海马下托』；须排除 前下托/旁下托/已有『海马下托』"),
    30: ("skip_absent", "0 处出现"),
}

# extra per-decision guards applied on top of the generic masking
LOOKBEHIND = {29: r"(?<![海马前旁内])"}

CHAPTER_FILES = sorted(glob.glob(str(REPO / "chap*" / "*.tex")))


def mask(text: str) -> list[bool]:
    """True where a character must not be edited (LaTeX commands, URLs, comments)."""
    n = len(text)
    m = [False] * n

    def block(a: int, b: int) -> None:
        for k in range(max(a, 0), min(b, n)):
            m[k] = True

    for mt in re.finditer(r"%.*", text):
        block(mt.start(), mt.end())
    for mt in re.finditer(r"\\(?:label|ref|eqref|cite|citep|citet|href|url|includegraphics)"
                          r"\s*(?:\[[^\]]*\])?\{[^}]*\}", text):
        block(mt.start(), mt.end())
    for mt in re.finditer(r"https?://\S+", text):
        block(mt.start(), mt.end())
    return m


def replace_safe(text: str, old: str, new: str, *, first_only: bool = False,
                 lookbehind: str = "") -> tuple[str, list[int]]:
    """Replace `old` -> `new` only at unmasked positions. Returns (text, line numbers)."""
    guard = mask(text)
    pat = re.compile((lookbehind or "") + re.escape(old))
    hits: list[tuple[int, int]] = []
    for mt in pat.finditer(text):
        if any(guard[k] for k in range(mt.start(), mt.end())):
            continue
        # a lookbehind match still spans only `old`
        hits.append((mt.start(), mt.end()))
        if first_only:
            break
    if not hits:
        return text, []

    parts: list[str] = []
    last = 0
    for a, b in hits:
        parts.append(text[last:a])
        parts.append(new)
        last = b
    parts.append(text[last:])
    new_text = "".join(parts)

    lines = [text.count("\n", 0, a) + 1 for a, _ in hits]
    return new_text, lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", type=int, nargs="*", help="restrict to these decision numbers")
    args = ap.parse_args()

    decisions = json.loads((OUT / "canonical_decisions.json").read_text(encoding="utf-8"))
    AUDIT.mkdir(parents=True, exist_ok=True)

    summary = {"applied": [], "skipped": [], "changed_files": {}}
    total_edits = 0

    for idx, dec in enumerate(decisions, start=1):
        if args.only and idx not in args.only:
            continue
        verdict, reason = VERDICTS.get(idx, ("skip_meta", "no verdict recorded"))
        if not verdict.startswith("apply"):
            summary["skipped"].append({"n": idx, "en": dec["en"], "verdict": verdict,
                                       "reason": reason})
            continue

        canonical = dec["canonical_zh"]
        for alias in dec["aliases_to_replace"]:
            if alias == canonical:
                continue
            per_file = {}
            for fp in CHAPTER_FILES:
                p = Path(fp)
                if p.parent.name == "chap0":
                    continue  # glossary is the authority itself; never rewrite it here
                text = p.read_text(encoding="utf-8")
                if alias not in text:
                    continue
                new_text, lines = replace_safe(
                    text, alias, canonical,
                    first_only=(verdict == "apply_first_mention"),
                    lookbehind=LOOKBEHIND.get(idx, ""),
                )
                if not lines:
                    continue
                per_file[str(p.relative_to(REPO))] = lines
                if not args.dry_run:
                    p.write_text(new_text, encoding="utf-8")
                total_edits += len(lines)
                summary["changed_files"].setdefault(str(p.relative_to(REPO)), 0)
                summary["changed_files"][str(p.relative_to(REPO))] += len(lines)

            if per_file:
                summary["applied"].append({
                    "n": idx, "en": dec["en"], "alias": alias, "canonical": canonical,
                    "verdict": verdict, "edits": sum(len(v) for v in per_file.values()),
                    "files": per_file,
                })

    mode = "DRY-RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] decisions applied={len(summary['applied'])} "
          f"skipped={len(summary['skipped'])} edits={total_edits}")
    for a in summary["applied"]:
        print(f"  #{a['n']:02d} {a['alias']} -> {a['canonical']}  ({a['edits']} 处)")

    if not args.dry_run:
        # Merge into the cumulative record instead of overwriting it: a --only run
        # must not erase the verdicts recorded by earlier runs.
        store = AUDIT / "canonical_apply.json"
        merged = {"applied": [], "skipped": [], "changed_files": {}}
        if store.exists():
            try:
                prev = json.loads(store.read_text(encoding="utf-8"))
                merged["applied"] = {a["n"]: a for a in prev.get("applied", [])}
                merged["skipped"] = {s["n"]: s for s in prev.get("skipped", [])}
                merged["changed_files"] = dict(prev.get("changed_files", {}))
            except (json.JSONDecodeError, KeyError):
                pass
        if isinstance(merged["applied"], list):
            merged["applied"] = {}
        if isinstance(merged["skipped"], list):
            merged["skipped"] = {}
        for a in summary["applied"]:
            merged["applied"][a["n"]] = a
        # Recompute the skipped table from the verdict ledger so that a --only run
        # still documents every decision it did not execute.
        applied_ns = set(merged["applied"])
        recomputed: dict[int, dict] = {}
        for idx, dec in enumerate(decisions, start=1):
            if idx in applied_ns:
                continue
            verdict, reason = VERDICTS.get(idx, ("skip_meta", "no verdict recorded"))
            if verdict.startswith("apply"):
                verdict = "skip_absent"
                reason = reason + "（正文已无该别体，无需改动）"
            recomputed[idx] = {"n": idx, "en": dec["en"], "verdict": verdict,
                               "reason": reason}
        merged["skipped"] = recomputed
        for f, n in summary["changed_files"].items():
            merged["changed_files"][f] = merged["changed_files"].get(f, 0) + n
        out = {
            "applied": [merged["applied"][k] for k in sorted(merged["applied"])],
            "skipped": [merged["skipped"][k] for k in sorted(merged["skipped"])],
            "changed_files": merged["changed_files"],
        }
        summary = out
        store.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        rows = ["# 全书术语统一执行日志", "",
                "由 `src/review/apply_canonical.py` 生成。glossary（`chap0/preface.tex`）作为术语权威，"
                "本脚本不改写它。", "",
                "## 已统一", "",
                "| # | 原译名 | 统一为 | 处数 | 判定 |", "|---|---|---|---|---|"]
        for a in summary["applied"]:
            rows.append(f"| {a['n']} | {a['alias']} | {a['canonical']} | {a['edits']} | {a['verdict']} |")
        rows += ["", "## 未执行及原因", "", "| # | 术语 | 判定 | 原因 |", "|---|---|---|---|"]
        for s in summary["skipped"]:
            rows.append(f"| {s['n']} | {s['en']} | {s['verdict']} | {s['reason']} |")
        (AUDIT / "canonical_apply.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
