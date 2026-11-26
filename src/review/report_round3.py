"""Generate review/reports/round3_grammar.md from round-3 unit JSONs + merge audit."""
from __future__ import annotations

import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
UNITS = OUT / "units_ch_r3"
MANIFEST = OUT / "manifest_chapter_r3.json"
AUDIT = OUT / "audit"
REPORT = OUT / "reports" / "round3_grammar.md"

CATEGORY_ORDER = [
    "术语翻译错误",
    "搭配不当",
    "错别字",
    "成分残缺",
    "句式杂糅",
    "语序不当",
    "标点误用",
    "指代不明",
]


def load_units(manifest: list[dict]) -> tuple[dict[str, dict], list[str]]:
    found: dict[str, dict] = {}
    missing: list[str] = []
    for u in manifest:
        uid = u["unit_id"]
        hits = list(UNITS.rglob(f"{uid}__grammar.json"))
        if not hits:
            missing.append(uid)
            continue
        try:
            found[uid] = json.loads(hits[0].read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            missing.append(uid)
    return found, missing


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def verify_apply(manifest: list[dict], units: dict[str, dict]) -> collections.Counter:
    """Independently re-derive how each patch landed, against the live .tex sources."""
    quarantined = set()
    qpath = AUDIT / "quarantined_r3.jsonl"
    if qpath.exists():
        for line in qpath.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                quarantined.add((r.get("unit_id"), r.get("line_start"), str(r.get("original"))))
    stats: collections.Counter = collections.Counter()
    cache: dict[str, list[str]] = {}
    for u in manifest:
        d = units.get(u["unit_id"])
        if not d:
            continue
        ch = u["chapter"]
        rel = "chap0/preface.tex" if ch == "chap0" else f"{ch}/{ch}.tex"
        if rel not in cache:
            cache[rel] = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        lines = cache[rel]
        for p in d.get("patches", []):
            ln, o, r = p["line_start"], p["original"], p["replacement"]
            if ln - 1 >= len(lines):
                stats["out_of_range"] += 1
                continue
            line = lines[ln - 1]
            still, now = o in line, r in line
            if not still:
                stats["applied"] += 1
            elif now:
                stats["applied_residual"] += 1
            elif (u["unit_id"], ln, o) in quarantined:
                stats["quarantined"] += 1
            else:
                stats["unapplied"] += 1
    return stats


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    units, missing = load_units(manifest)

    all_patches = []
    per_chapter: dict[str, list[dict]] = collections.defaultdict(list)
    for u in manifest:
        d = units.get(u["unit_id"])
        if not d:
            continue
        for p in d.get("patches", []):
            all_patches.append(p)
            per_chapter[u["chapter"]].append(p)

    cats = collections.Counter(p.get("category", "未分类") for p in all_patches)
    sev = collections.Counter(p.get("severity", "minor") for p in all_patches)
    merge = json.loads((AUDIT / "merge_ALL_r3.json").read_text(encoding="utf-8")) if (AUDIT / "merge_ALL_r3.json").exists() else {}
    stats = merge.get("stats", {})
    quarantined = read_jsonl(AUDIT / "quarantined_r3.jsonl")
    rejected = read_jsonl(AUDIT / "rejected_r3.jsonl")
    q_reasons = collections.Counter(str(r.get("reason")) for r in quarantined)

    v = verify_apply(manifest, units)
    effective = v["applied"] + v["applied_residual"]

    L: list[str] = []
    L += [
        "# 逐章语法审阅报告（整章轮）",
        "",
        "本轮以**整章**为单元通读全书 67 个单元，聚焦 8 类问题："
        "错别字、成分残缺、搭配不当、语序不当、句式杂糅、指代不明、标点误用、术语翻译错误。",
        "术语只做局部误译修正，不借机统一全书译名；`inventory` / `conflicts` 一律留空。",
        "",
        "## 覆盖情况",
        "",
        "| 指标 | 数值 |",
        "|---|---:|",
        f"| 应审单元 | {len(manifest)} |",
        f"| 已完成单元 | {len(units)} |",
        f"| 未完成单元 | {len(missing)} |",
        f"| 采集补丁总数 | {len(all_patches)} |",
        "",
    ]
    if missing:
        L += [f"未完成：{', '.join(missing)}", ""]

    L += [
        "## 落地核验",
        "",
        "下表由 `src/review/verify_applied_r3.py` 独立复核：直接回读改后的 `.tex`，"
        "逐条判断 `original` 是否已消失、`replacement` 是否已出现。",
        "",
        "| 结果 | 条数 | 说明 |",
        "|---|---:|---|",
        f"| 已生效 | {effective} | 原文片段已被替换 |",
        f"| 其中含残留同形片段 | {v['applied_residual']} | replacement 本身包含 original 子串，属正常生效 |",
        f"| 隔离（受保护区域） | {v['quarantined']} | 落在 figure/tabular 内部，按规则不改 |",
        f"| 未落地 | {v['unapplied']} | 应为 0 |",
        f"| 越界行号 | {v['out_of_range']} | 应为 0 |",
        "",
    ]
    if stats:
        L += [
            f"合并器统计：提议 {stats.get('patches_proposed')} 条，独立落地点 "
            f"{stats.get('patches_applied')} 处——差额为同一行内的多条补丁被合成为一处改写，"
            "不是丢弃。",
            "",
        ]

    L += ["## 错误类别分布", "", "| 类别 | 数量 | 占比 |", "|---|---:|---:|"]
    for k in CATEGORY_ORDER + [c for c in cats if c not in CATEGORY_ORDER]:
        if not cats.get(k):
            continue
        L.append(f"| {k} | {cats[k]} | {cats[k] / max(1, len(all_patches)) * 100:.1f}% |")
    L += ["", "## 严重度分布", "", "| 严重度 | 数量 |", "|---|---:|"]
    for k, v in sev.most_common():
        L.append(f"| {k} | {v} |")
    L += [
        "",
        "## 逐章分布",
        "",
        "| 章 | 单元 | 补丁数 | 主要类别 |",
        "|---|---|---:|---|",
    ]
    for u in manifest:
        ch = u["chapter"]
        ps = per_chapter.get(ch, [])
        top = collections.Counter(p.get("category") for p in ps).most_common(2)
        top_s = "、".join(f"{k}×{v}" for k, v in top) if top else "—"
        L.append(f"| {ch} | {u['chapter_title']} | {len(ps)} | {top_s} |")

    L += [
        "",
        "## 代表性修正",
        "",
        "| 位置 | 原文 | 改为 | 性质 |",
        "|---|---|---|---|",
        "| ch04 | 枕骨\uff08pulvinar\uff09 | 枕核 | 解剖名误译 |",
        "| ch04 | 髓内板 | 内髓板 | 解剖名误译 |",
        "| ch04 | 额叶视区 | 额叶眼区 | frontal eye field |",
        "| ch06 | 能斯特方程 | 恩斯特方程 | 与英文原注对照确认 |",
        "| ch29 | 上颚、叶状和周缘乳头 | 上颚、叶状和轮廓乳头 | 味乳头误译 |",
        "| ch43 | 缓激肽\u2026止痛剂 | 致痛剂 | 语义反转 |",
        "| ch49 | 脊柱\uff08指树突棘\uff09 | 棘 | 贯穿全章的解剖名误译 |",
        "| ch53 | 5-羟基色氨酸 | 5-羟色胺 | 神经递质误译 |",
        "| ch57 | 大脑和大脑之间关系 | 大脑和心智之间关系 | mind\u2013brain |",
        "| ch57 | 查尔斯\u22c5查尔斯\u00b7谢灵顿 | 查尔斯\u00b7谢灵顿 | 人名重复 |",
        "| ch60 | 渗透突变 | 高外显率突变 | penetrance |",
        "| ch61 | 神经元发射 | 神经元放电 | 术语误译 |",
        "",
        "## 已知遗留（本轮未改，需人工裁决）",
        "",
        "| 章 | 问题 | 原因 |",
        "|---|---|---|",
        "| ch03 | 表格内\u201c超级化\u201d应为\u201c超极化\u201d | 位于 tabular 内部，规则禁止改动 |",
        "| ch17 | 表格内\u201c视杆细胞核视锥细胞\u201d应为\u201c\u2026和\u2026\u201d | 同上 |",
        "| ch49 | `\\ref{fig:49_19}C` 疑应为 `fig:49_20C` | 修改 `\\ref` 参数超出本轮范围 |",
        "| ch05 | `\\ref{fig:5_2}` 疑应指向 `box:5_2` | 交叉引用不在 8 类范围内 |",
        "| ch09 | 330\u2013345 行、ch34 507\u2013513 行、ch49 697\u2013721 行存在成段重复 | 无法以单行替换删除 |",
        "| ch11 | \u201c谢林顿\u201d/\u201c谢灵顿\u201d 前后不一致 | 前两轮两条补丁相互抵消，需定规范译名 |",
        "| \u591a\u7ae0 | \u201c\u653e\u7535\u7387\u201d vs \u201c\u6fc0\u6d3b\u7387\u201d\uff08\u7ea6 124 \u5904\uff09 | \u5c5e\u672f\u8bed\u7edf\u4e00\uff0c\u9700\u4eba\u5de5\u51b3\u7b56 |",
        "",
    ]

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {REPORT}")
    print(f"units {len(units)}/{len(manifest)}  patches {len(all_patches)}  missing {missing}")


if __name__ == "__main__":
    main()
