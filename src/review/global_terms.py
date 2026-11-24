"""Consolidate per-section terminology inventories into canonical decisions."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"

CANONICAL_TARGETS = {
    "神经元柱", "综合症", "下颞", "训练", "二维视图", "辨别", "激活率", "区域",
    "面部识别块", "视觉", "记录", "细胞", "显著", "群体", "目标识别", "低层",
    "中层", "高层", "记忆", "知觉恒常性", "下行", "投射", "回路",
}


def norm_en(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"[^a-z0-9 +\-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def main() -> None:
    inv_path = OUT / "global" / "inventory.jsonl"
    rows = [json.loads(l) for l in inv_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    glossary = json.loads((OUT / "glossary_index.json").read_text(encoding="utf-8"))
    gl: dict[str, list[str]] = defaultdict(list)
    for row in glossary:
        gl[norm_en(row["en"])].append(row["zh"])

    groups: dict[str, dict] = defaultdict(lambda: {"zh": Counter(), "units": defaultdict(set)})
    for r in rows:
        en, zh = norm_en(str(r.get("en", ""))), str(r.get("zh", "")).strip()
        if not en or not zh or r.get("source") == "inferred":
            continue
        groups[en]["zh"][zh] += 1
        groups[en]["units"][zh].add(r.get("unit_id", ""))

    decisions = []
    for en, g in sorted(groups.items()):
        variants = [z for z, _ in g["zh"].most_common()]
        if len(variants) < 2:
            continue
        canonical, basis = None, ""
        for z in gl.get(en, []):
            if z in variants:
                canonical, basis = z, "glossary"
                break
        if canonical is None:
            targets = [z for z in variants if z in CANONICAL_TARGETS]
            if len(targets) == 1:
                canonical, basis = targets[0], "CHANGELOG"
        if canonical is None:
            canonical, basis = g["zh"].most_common(1)[0][0], "majority"
        decisions.append({
            "en": en, "canonical_zh": canonical,
            "variants": {z: g["zh"][z] for z in variants},
            "aliases_to_replace": [z for z in variants if z != canonical],
            "basis": basis,
            "affected_units": sorted(set().union(*g["units"].values())),
        })
    (OUT / "global" / "canonical_decisions.json").write_text(
        json.dumps(decisions, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = [f"# 全书术语统一候选（{len(decisions)} 组冲突）", "",
             "| 英文 | 规范译名 | 其他译名（次数） | 依据 | 影响单元 |", "|---|---|---|---|---:|"]
    for d in decisions:
        others = "、".join(f"{k}({v})" for k, v in d["variants"].items() if k != d["canonical_zh"])
        lines.append(f"| {d['en']} | {d['canonical_zh']} | {others} | {d['basis']} | {len(d['affected_units'])} |")
    (OUT / "reports").mkdir(parents=True, exist_ok=True)
    (OUT / "reports" / "terms.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"inventory={len(rows)} groups={len(groups)} conflicts={len(decisions)}")


if __name__ == "__main__":
    main()
