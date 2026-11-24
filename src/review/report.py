"""Aggregate per-part review results into review/reports/partNN.md."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True)
    args = ap.parse_args()
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    units = [u for u in manifest if u["part_id"] == args.part]
    results = list((OUT / "units" / args.part).rglob("*.json"))
    patches = list((OUT / "patches" / args.part).rglob("*__patch.json"))
    applied = []
    for p in patches:
        applied += json.loads(p.read_text(encoding="utf-8")).get("applied", [])
    cats = Counter(p.get("category", "未分类") for p in applied)
    sev = Counter(p.get("severity", "minor") for p in applied)
    agents_expected = 2 * len(units)
    covered = {p.name.split("__")[0] for p in results}
    lines = [
        f"# {args.part} 审阅报告", "",
        f"- 单元数：{len(units)}；应跑 agent：{agents_expected}；已产出结果：{len(results)}；覆盖单元：{len(covered)}",
        f"- 已应用补丁：{len(applied)}；涉及单元：{len(patches)}", "",
        "## 错误类别分布", "",
        "| 类别 | 数量 |", "|---|---:|",
    ]
    for k, v in cats.most_common():
        lines.append(f"| {k} | {v} |")
    lines += ["", "## 严重度分布", "", "| 严重度 | 数量 |", "|---|---:|"]
    for k, v in sev.most_common():
        lines.append(f"| {k} | {v} |")
    lines += ["", "## 未完成单元", ""]
    missing = [u["unit_id"] for u in units if u["unit_id"] not in covered]
    lines.append("、".join(missing[:80]) if missing else "无")
    lines += ["", "## 说明", "",
              "- 校验方式：行数不变、花括号平衡、环境配对、命令多重集不变、保护区域逐字节一致、单单元汉字变化 ≤ ±20。",
              "- 本环境未安装 xelatex，未做完整编译验证。", ""]
    report = OUT / "reports" / f"{args.part}.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("\n".join(lines), encoding="utf-8")
    print(f"report: {report} ({len(applied)} patches, {len(covered)}/{len(units)} units)")


if __name__ == "__main__":
    main()
