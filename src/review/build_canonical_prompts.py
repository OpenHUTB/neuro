"""Create per-unit prompts for applying canonical terminology decisions."""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
PROMPTS = OUT / "prompts_canonical"

TEMPLATE = """# 任务：应用全书术语统一决策（{uid}）

你是术语一致性执行者。只按下列已确定的规范译名，把本小节中的**旧译名**替换为规范译名。
- 只替换作为术语出现的旧译名；普通词语义、引文、书名、URL、`\\label`/`\\ref`/`\\cite` 参数不得改。
- 保留全部 LaTeX 命令与花括号；`original` 必须是该行精确且唯一的子串；`replacement` 单行无换行。
- 不合并/拆分行，不改注释行与 figure 环境内部（`\\caption` 文字除外）。
- category 统一填 `术语统一`，basis 填 `canonical:<英文>`，confidence 按把握程度给 0.7–0.95。

## 本单元决策
{decisions}

## 原文
- 文件：`{src}`
- 行范围：{start}–{end}

## 输出
写入 `{out}`，JSON 信封与常规审阅一致（schema_version=1.0，unit_id={uid}，agent=terms，inventory/conflicts 为空数组）。
完成后回复一行状态。
"""


def main() -> None:
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    by_unit = {u["unit_id"]: u for u in manifest}
    decisions = json.loads((OUT / "global" / "canonical_decisions.json").read_text(encoding="utf-8"))
    per_unit: dict[str, list[dict]] = defaultdict(list)
    for d in decisions:
        for uid in d["affected_units"]:
            if uid in by_unit:
                per_unit[uid].append(d)
    n = 0
    for uid, ds in per_unit.items():
        u = by_unit[uid]
        src = ROOT / u["chapter"] / (u["chapter"] + ".tex")
        lines = []
        for d in ds:
            aliases = "、".join(d["aliases_to_replace"])
            lines.append(f"- `{aliases}` → `{d['canonical_zh']}`（英文：{d['en']}；依据：{d['basis']}）")
        path = PROMPTS / u["part_id"] / u["chapter"] / f"{uid}__canon.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        out = OUT / "units_canonical" / u["part_id"] / u["chapter"] / f"{uid}__canon.json"
        path.write_text(TEMPLATE.format(uid=uid, decisions="\n".join(lines), src=src,
                                        start=u["start_line"], end=u["end_line"], out=out),
                        encoding="utf-8")
        n += 1
    print(f"canonical prompts: {n} units")


if __name__ == "__main__":
    main()
