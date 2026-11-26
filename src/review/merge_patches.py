"""Merge grammar/terminology agent patches into .tex files centrally.

Agents only write JSON under review/units/. This script validates every
patch, resolves conflicts, enforces LaTeX invariants, writes the source
files, and leaves a full audit trail under review/patches and review/audit.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from texcheck import compare

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
CATEGORIES = {"错别字", "成分残缺", "搭配不当", "语序不当", "句式杂糅",
              "指代不明", "标点误用", "术语翻译错误", "术语统一", "体例统一"}
# Agents sometimes emit English slugs; map them onto the canonical enum instead
# of dropping an otherwise valid patch.
CATEGORY_ALIASES = {
    "term-unification": "术语统一", "term.unify": "术语统一", "term_unify": "术语统一",
    "术语统一": "术语统一", "style-term": "术语统一", "style.term": "术语统一",
    "term-translation": "术语翻译错误", "term.translation": "术语翻译错误",
    "term_translation": "术语翻译错误", "term.person_name": "术语翻译错误",
    "术语翻译错误": "术语翻译错误",
    "体例": "体例统一", "style": "体例统一", "style-consistency": "体例统一",
    "typography": "体例统一", "标点": "标点误用", "punctuation": "标点误用",
    "typo": "错别字", "错别字": "错别字",
}
SEVERITIES = {"critical", "major", "minor"}
_REF_CMD = re.compile(r"\\(label|ref|cite|href|includegraphics|footnote)\s*(\{[^{}]*\})?")


def _ref_multiset(text: str) -> Counter:
    """Multiset of cross-reference-ish commands (name + first brace argument)."""
    return Counter((m.group(1), m.group(2) or "") for m in _REF_CMD.finditer(text))


def repair_invalid_escapes(text: str) -> str:
    """Double backslashes that start an invalid JSON escape (e.g. \\ce{}, \\gamma).

    Walks the decoder's own error positions instead of regex-scanning, because a
    naive scan would also break legitimate ``\\\\`` pairs.
    """
    for _ in range(300):
        try:
            json.loads(text)
            return text
        except json.JSONDecodeError as exc:
            pos = exc.pos
            if text[pos:pos + 1] != "\\":
                raise
            text = text[:pos] + "\\" + text[pos:]
    return text


def load_json(path: Path):
    text = path.read_text(encoding="utf-8").strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        fixed = repair_invalid_escapes(text)
        data = json.loads(fixed)
        path.write_text(fixed, encoding="utf-8")
        return data


def read_lines(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return fh.readlines()


def write_lines(path: Path, lines: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        fh.writelines(lines)


def in_caption(lines: list[str], line_no: int) -> bool:
    """True when line_no lies inside a \\caption{...} spanning several lines."""
    for i in range(line_no - 1, max(-1, line_no - 201), -1):
        if "\\caption{" not in lines[i]:
            continue
        depth, esc = 0, False
        for ch in "".join(lines[i:line_no]):
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
        return depth > 0
    return False


def effective_protected(ranges: list[list[int]], lines: list[str]) -> list[list[int]]:
    """Protected ranges with caption text removed (captions are editable)."""
    out: list[list[int]] = []
    for a, b in ranges:
        start = None
        for n in range(a, b + 1):
            editable = "\\caption" in lines[n - 1] or in_caption(lines, n)
            if not editable and start is None:
                start = n
            if editable and start is not None:
                out.append([start, n - 1])
                start = None
        if start is not None:
            out.append([start, b])
    return out


def is_protected(line_no: int, ranges: list[list[int]], line: str,
                 lines: list[str] | None = None) -> bool:
    if not any(a <= line_no <= b for a, b in ranges):
        return False
    return not ("\\caption" in line or (lines is not None and in_caption(lines, line_no)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-partial", action="store_true")
    ap.add_argument("--batch", default="", help="free-form batch tag for logs")
    ap.add_argument("--force", action="store_true", help="reprocess already-applied units")
    ap.add_argument("--manifest", default=None, help="manifest path (default review/manifest.json)")
    ap.add_argument("--units-root", default=None, help="unit JSON root (default review/units)")
    ap.add_argument("--audit-ns", default="",
                    help="namespace for audit/global outputs, e.g. _r3; keeps earlier rounds intact")
    args = ap.parse_args()
    ns = args.audit_ns

    manifest_path = Path(args.manifest) if args.manifest else OUT / "manifest.json"
    units_root = Path(args.units_root) if args.units_root else OUT / "units"
    manifest = load_json(manifest_path)
    units = [u for u in manifest if not args.part or u["part_id"] == args.part]
    processed_uids = {u["unit_id"] for u in units}
    evaluated_uids: set[str] = set()
    quarantined: list[dict] = []
    conflicts: list[dict] = []
    rejected: list[dict] = []
    applied: list[dict] = []
    inventory: list[dict] = []
    line_cache: dict[str, list[str]] = {}
    file_cache: dict[str, str] = {}
    stats = Counter()
    applied_units_path = OUT / "audit" / f"applied_units{ns}.json"
    applied_units: set[str] = set()
    if applied_units_path.exists():
        applied_units = set(json.loads(applied_units_path.read_text(encoding="utf-8")))

    for unit in units:
        uid = unit["unit_id"]
        if uid in applied_units and not args.force:
            stats["skipped_already_applied"] += 1
            continue
        results = []
        for agent in ("grammar", "terms"):
            p = units_root / unit["part_id"] / unit["chapter"] / f"{uid}__{agent}.json"
            if not p.exists():
                stats["missing_result"] += 1
                continue
            try:
                data = load_json(p)
            except Exception as exc:
                quarantined.append({"unit_id": uid, "agent": agent, "reason": f"bad_json:{exc}"})
                stats["bad_json"] += 1
                continue
            if data.get("schema_version") != "1.0" or data.get("unit_id") != uid or data.get("agent") != agent:
                quarantined.append({"unit_id": uid, "agent": agent, "reason": "envelope_mismatch"})
                stats["envelope_mismatch"] += 1
                continue
            results.append(data)
            for item in data.get("inventory", []):
                inventory.append({"unit_id": uid, **item})
        if not results or (len(results) < 2 and not args.allow_partial):
            continue
        evaluated_uids.add(uid)

        rel = ("chap0/preface.tex" if unit["chapter"] == "chap0"
               else unit["chapter"] + "/" + unit["chapter"] + ".tex")
        src = ROOT / rel
        if rel not in line_cache:
            line_cache[rel] = read_lines(src)
            file_cache[rel] = "".join(line_cache[rel])
        lines = line_cache[rel]
        candidates: list[dict] = []
        for data in results:
            for raw in data.get("patches", []):
                stats["patches_proposed"] += 1
                try:
                    start = int(raw["line_start"])
                    end = int(raw["line_end"])
                    old = str(raw["original"])
                    new = str(raw["replacement"])
                    conf = float(raw.get("confidence", 1.0))
                    cat = str(raw.get("category", "")).strip()
                    cat = CATEGORY_ALIASES.get(cat.lower(), CATEGORY_ALIASES.get(cat, cat))
                except Exception as exc:
                    quarantined.append({"unit_id": uid, "reason": f"bad_patch:{exc}"})
                    continue
                if not old or "\n" in new or start != end or not (unit["start_line"] <= start <= unit["end_line"]):
                    quarantined.append({"unit_id": uid, "reason": "patch_shape", "line_start": start})
                    continue
                if conf < 0.6:
                    quarantined.append({"unit_id": uid, "reason": "low_confidence", "line_start": start,
                                        "original": old, "replacement": new})
                    continue
                if cat not in CATEGORIES and cat:
                    quarantined.append({"unit_id": uid, "reason": "bad_category", "category": cat})
                    continue
                line = lines[start - 1]
                if line.count(old) != 1:
                    quarantined.append({"unit_id": uid, "reason": "original_not_unique", "line_start": start,
                                        "original": old})
                    continue
                if is_protected(start, unit["protected_ranges"], line, lines):
                    quarantined.append({"unit_id": uid, "reason": "protected", "line_start": start,
                                        "original": old})
                    continue
                if _ref_multiset(old) != _ref_multiset(new):
                    # a patch must never add or remove a cross-reference / citation
                    quarantined.append({"unit_id": uid, "reason": "ref_cmd_changed",
                                        "line_start": start, "original": old, "replacement": new})
                    stats["patch_ref_changed"] += 1
                    continue
                candidates.append({"unit_id": uid, "line_start": start, "original": old,
                                   "replacement": new, "category": cat,
                                   "severity": raw.get("severity", "minor") if raw.get("severity") in SEVERITIES else "minor",
                                   "rationale": str(raw.get("rationale", "")),
                                   "basis": str(raw.get("basis", "")), "confidence": conf,
                                   "agent": data["agent"]})

        # de-duplicate and resolve same-line conflicts by composing longest-first
        by_key: dict[tuple, dict] = {}
        for p in candidates:
            key = (p["line_start"], p["original"])
            if key not in by_key or p["confidence"] > by_key[key]["confidence"]:
                by_key[key] = p
        by_line: dict[int, list[dict]] = defaultdict(list)
        for p in by_key.values():
            by_line[p["line_start"]].append(p)
        accepted: list[dict] = []
        for lineno, group in by_line.items():
            replacements = {p["replacement"] for p in group}
            if len(replacements) == 1:
                accepted.append(group[0])
                continue
            cur = lines[lineno - 1]
            composed = sorted(group, key=lambda p: -len(p["original"]))
            ok = True
            for p in composed:
                if cur.count(p["original"]) != 1:
                    ok = False
                    break
                cur = cur.replace(p["original"], p["replacement"], 1)
            if ok:
                merged = dict(group[0])
                merged["replacement"] = cur
                merged["composed_from"] = [p["original"] for p in composed]
                accepted.append(merged)
            else:
                conflicts.append({"unit_id": uid, "line_start": lineno,
                                  "candidates": [{"original": p["original"], "replacement": p["replacement"],
                                                  "agent": p["agent"], "basis": p["basis"]} for p in group]})
                stats["conflicts"] += 1

        if not accepted:
            if len(results) >= 2:
                applied_units.add(uid)
            else:
                stats["partial_unit_not_sealed"] += 1
            continue
        before = "".join(lines)
        after_lines = list(lines)
        for p in accepted:
            if "composed_from" in p:
                after_lines[p["line_start"] - 1] = p["replacement"]
            else:
                after_lines[p["line_start"] - 1] = lines[p["line_start"] - 1].replace(
                    p["original"], p["replacement"], 1)
        after = "".join(after_lines)
        # CJK delta guards against wholesale rewrites; scale it with patch count so
        # a chapter with 60 legitimate wording fixes is not rejected outright.
        cjk_bound = max(45, min(400, 3 * len(accepted)))
        issues = compare(before, after, effective_protected(unit["protected_ranges"], lines),
                         cjk_delta=cjk_bound)
        if issues:
            rejected.append({"unit_id": uid, "issues": issues})
            stats["units_rejected"] += 1
            continue
        stats["units_applied"] += 1
        stats["patches_applied"] += len(accepted)
        if len(results) >= 2:
            applied_units.add(uid)
        else:
            stats["partial_unit_not_sealed"] += 1
        if not args.dry_run:
            write_lines(src, after_lines)
            line_cache[rel] = after_lines
            file_cache[rel] = after
            pdir = OUT / "patches" / unit["part_id"] / unit["chapter"]
            adir = OUT / "audit" / unit["part_id"] / unit["chapter"]
            pdir.mkdir(parents=True, exist_ok=True)
            adir.mkdir(parents=True, exist_ok=True)
            (pdir / f"{uid}__patch{ns}.json").write_text(
                json.dumps({"unit_id": uid, "applied": accepted}, ensure_ascii=False, indent=1),
                encoding="utf-8")
            audit = [f"# {uid} 审阅改动", "", f"- 章：{unit['chapter']} / {unit['chapter_title']}",
                     f"- 小节：{unit['heading']}", f"- 原文件行：{unit['start_line']}–{unit['end_line']}", ""]
            for p in accepted:
                n = p["line_start"]
                audit += [f"## 第 {n} 行 — {p['category']}（{p['severity']}）",
                          f"- 改前：`{lines[n-1].rstrip()}`", f"- 改后：`{after_lines[n-1].rstrip()}`",
                          f"- 理由：{p['rationale']}", f"- 依据：{p['basis']} / {p['agent']}", ""]
            (adir / f"{uid}__before_after{ns}.md").write_text("\n".join(audit), encoding="utf-8")
            applied += accepted

    (OUT / "global").mkdir(parents=True, exist_ok=True)
    (OUT / "audit").mkdir(parents=True, exist_ok=True)
    applied_units_path.write_text(json.dumps(sorted(applied_units), ensure_ascii=False, indent=0),
                                  encoding="utf-8")

    # inventory + conflicts are cumulative: drop rows of units (re)evaluated in
    # this run, keep every other unit's rows intact, then append the new ones.
    inv_path = OUT / "global" / f"inventory{ns}.jsonl"
    old_inv: list[dict] = []
    if inv_path.exists():
        for line in inv_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    old_inv.append(json.loads(line))
                except Exception:
                    pass
    merged_inv = [x for x in old_inv if x.get("unit_id") not in evaluated_uids] + inventory
    inv_path.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in merged_inv),
                        encoding="utf-8")

    conf_path = OUT / "global" / f"conflicts{ns}.json"
    old_conf: list[dict] = []
    if conf_path.exists():
        try:
            old_conf = json.loads(conf_path.read_text(encoding="utf-8"))
        except Exception:
            old_conf = []
    merged_conf = [x for x in old_conf if x.get("unit_id") not in evaluated_uids] + conflicts
    conf_path.write_text(json.dumps(merged_conf, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "audit" / f"quarantined{ns}.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in quarantined), encoding="utf-8")
    rej_path = OUT / "audit" / f"rejected{ns}.jsonl"
    old_rej: list[dict] = []
    if rej_path.exists():
        for line in rej_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    old_rej.append(json.loads(line))
                except Exception:
                    pass
    merged_rej = [x for x in old_rej if x.get("unit_id") not in evaluated_uids] + rejected
    rej_path.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in merged_rej),
                        encoding="utf-8")
    summary = {"timestamp": datetime.now().isoformat(timespec="seconds"),
               "part": args.part or "ALL", "dry_run": args.dry_run,
               "batch": args.batch, "stats": dict(stats), "inventory_items": len(inventory)}
    (OUT / "audit" / f"merge_{args.part or 'ALL'}{ns}.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
