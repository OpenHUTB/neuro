"""Build the round-3, grammar-only chapter review prompts.

Differences from the v2 round:
  * one unit per chapter (glossary still split into 3), read from a manifest
    rebuilt against the CURRENT source state (`manifest_chapter_r3.json`);
  * grammar categories only, no terminology/style inventory or conflicts;
  * agent output goes to review/units_ch_r3/ so round-2 JSON is preserved;
  * the prompt explicitly warns about fixes already landed, so agents do not
    "correct" 羟色胺 back to 羟色氨 or re-flag the repaired figure label.

Writes 67 prompts under review/prompts_ch_r3/.
"""
from __future__ import annotations

import json
from pathlib import Path

from build_prompts_chapter import COMMON, OUT, ROOT, READ_PLAN, WINDOW

MANIFEST = OUT / "manifest_chapter_r3.json"
PROMPTS = OUT / "prompts_ch_r3"
UNITS = OUT / "units_ch_r3"

HEAD = """# 任务：第二轮整章语法与措辞审阅（问题 1）

你是《神经科学原理》第六版中文译本的逐章校对者。这是**第二轮**审阅：源文件已经过一轮全章校对和编译验证，因此请只报告仍然存在的、确有把握的错误，不要重复已经修好的问题。

## 审阅范围（仅限这 8 类）
1. 错别字
2. 成分残缺
3. 搭配不当
4. 语序不当
5. 句式杂糅
6. 指代不明
7. 标点误用
8. 术语翻译错误

**不在范围内**：术语统一、体例统一、排版美观、观点或事实本身的对错。
术语翻译错误只做局部修正（例如把明显译错的人名、药名、解剖名改对），**不要借机决定全书统一译名**。`inventory` 与 `conflicts` 一律输出空数组。

## 已经修好、不要再报的内容
- `5-羟色胺` / `羟色胺能` 是正确译法；旧的错误写法 `羟色氨` 已全部清理，只剩合法的 `羟色氨酸`（5-羟色氨酸，5-HTP）。**不要把它改回 `羟色氨`。**
- 第 61 章图 61.7 的 `\\label` 已移到 `\\caption` 之后，编号 61.6.3 已正常解析。
- 数学式里的减号已统一为 ASCII `-`；术语表中的撇号、罗马数字已修好。
- 上一轮已作为「待人工裁决」挂起的同业冲突（`review/global/conflicts.json`）不要再提。

## 质量要求
- 只报**高把握**问题：confidence 建议 ≥ 0.75（低于 0.6 会被丢弃）。
- 每条 patch 的 `original` 必须是该行中精确且唯一的子串；若同一子串在该行出现两次，不要提这条 patch。
- 不要为追求数量而提风格性改写；宁缺毋滥。

必读：{style}
"""


def prompt_for(unit: dict) -> str:
    uid = unit["unit_id"]
    chapter = unit["chapter"]
    src = ROOT / chapter / ("preface.tex" if chapter == "chap0" else chapter + ".tex")
    start, end = unit["start_line"], unit["end_line"]
    is_gloss = unit["level"] == "glossary"
    cap = 40 if is_gloss else 80
    out = UNITS / unit["part_id"] / chapter / f"{uid}__grammar.json"
    lines = [
        HEAD.format(style=OUT / "style_rules.md"), "",
        f"## 本章信息\n- unit_id: `{uid}`\n- part: {unit['part_id']}\n"
        f"- 章: {unit['chapter_title']}\n- 层级: {unit['level']}\n"
        f"- 范围: {start}–{end}（{unit['n_lines']} 行）\n",
        READ_PLAN.format(start=start, end=end, n_lines=unit["n_lines"], window=WINDOW,
                         start0=start - 1, s2=start - 1 + WINDOW, cap=cap),
        f"## 原文（只读，以磁盘上的当前内容为准）\n- 文件: `{src}`\n",
        f"## 输出路径（必须写到这里）\n`{out}`\n",
        COMMON.format(uid=uid, agent="grammar", start=start, end=end),
    ]
    return "\n".join(lines)


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    n = 0
    for unit in manifest:
        path = PROMPTS / unit["part_id"] / unit["chapter"] / f"{unit['unit_id']}__grammar.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(prompt_for(unit), encoding="utf-8")
        n += 1
    print(f"round-3 grammar prompts written: {n}")
    print(f"manifest: {MANIFEST}")
    print(f"outputs : {UNITS}")


if __name__ == "__main__":
    main()
