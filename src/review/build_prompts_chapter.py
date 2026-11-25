"""Generate one self-contained prompt per chapter-level unit (v2 review mode).

Units come from review/manifest_chapter.json: one per chapter, plus 3 glossary
segments. Because a chapter is far larger than a section, the prompt tells the
agent to page through the file in fixed windows and only then emit one JSON.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
PROMPTS = OUT / "prompts_ch"
UNITS = OUT / "units_ch"
MANIFEST = OUT / "manifest_chapter.json"
WINDOW = 300

COMMON = """## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [{start},{end}] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \\caption 文字可改）。
- 完整保留 \\label \\ref \\cite \\href \\footnote \\includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence（≥0.6 才会被采纳）。
- 只报本章范围内的问题；同一错误只报一次；已在 `% TODO` 注释中标注的争议点不要重复报。

## 输出 JSON 格式（只输出一个 JSON 对象，不要额外说明）
```json
{{"schema_version":"1.0","unit_id":"{uid}","agent":"{agent}","status":"ok|flagged|error",
 "patches":[{{"id":"g001","line_start":0,"line_end":0,"original":"…","replacement":"…",
   "category":"…","severity":"minor|major|critical","rationale":"…","confidence":0.9,"basis":"…"}}],
 "inventory":[{{"kind":"concept|abbrev|symbol|style","zh":"…","en":"…","source":"glossary|pdf|inferred","line_start":0}}],
 "conflicts":[{{"en":"…","variants":["…"],"proposed_canonical":"…","basis":"…"}}],"notes":""}}
```

## 完成后
在最终回复中给出一行状态：`{uid} {agent} <status> <patch_count> <输出路径>`。不要在正文中重复整份 JSON。
"""

GRAMMAR = """# 任务：整章语法与措辞审阅（问题 1）

你是《神经科学原理》第六版中文译本的逐章校对者。本章只有一个审阅单元，覆盖原文一个完整文件。
仅审阅 8 类错误：错别字、成分残缺、搭配不当、语序不当、句式杂糅、指代不明、标点误用、术语翻译错误。
术语疑似错误只提出局部修正，**不要决定全书统一译名**（那是术语 agent 的职责）。
inventory 和 conflicts 留空数组即可。

必读：{style}
"""

TERMS = """# 任务：整章术语与体例审阅（问题 2）

你是《神经科学原理》第六版中文译本的术语与一致性审阅者。本章只有一个审阅单元。
1) 盘点本章最重要的概念、缩写、符号、体例，**inventory 15–40 项**，覆盖本章核心术语；英文原文优先查术语表提示，查不到再看英文 PDF 摘录（只看最可疑的若干术语，不要通读），仍无法确定则 source 写 "inferred"（不得臆造）。
2) 对照术语表、CHANGELOG 既有决策、README 体例以及本章内部，找出同一概念多译名、缩写/符号/体例不一致，提出唯一规范译名与依据；**conflicts 最多 20 条**。
3) 只对"术语翻译错误"或"术语统一"提 patch；一般语法问题留给语法 agent。patch 按"同一术语全章一致"批量处理，总数控制在 40 条以内。
4) 术语表单元：只改 `&&` 右侧中文，保留 \\href 与 LaTeX 命令；同一缩写全段统一。

必读：{style}
"""

READ_PLAN = """## 阅读方式（本章较大，必须读完）
- 原文范围：第 {start}–{end} 行，共 {n_lines} 行。**必须分窗读完全部范围，不要只读开头就下结论。**
- 每窗 {window} 行，顺序推进：Read(offset={start0}, limit={window})，然后 offset={s2}, limit={window}，依此类推，直到覆盖第 {end} 行。
- Read 的 offset 是 0-based 行偏移，输出左侧数字即原文件 1-based 行号；patch 的行号一律用这个数字。
- 建议边读边记候选问题（行号 + 原文片段），全部读完后统一输出一份 JSON。
- 本章问题可能较多，patches 控制在 {cap} 条以内，优先 major / critical。
"""


def prompt_for(unit: dict, agent: str) -> str:
    uid = unit["unit_id"]
    chapter = unit["chapter"]
    src = ROOT / chapter / ("preface.tex" if chapter == "chap0" else chapter + ".tex")
    start, end = unit["start_line"], unit["end_line"]
    is_gloss = unit["level"] == "glossary"
    cap = 40 if is_gloss else (80 if agent == "grammar" else 40)
    head = (GRAMMAR if agent == "grammar" else TERMS).format(style=OUT / "style_rules.md")
    out = UNITS / unit["part_id"] / chapter / f"{uid}__{agent}.json"
    lines = [
        head, "",
        f"## 本章信息\n- unit_id: `{uid}`\n- part: {unit['part_id']}\n"
        f"- 章: {unit['chapter_title']}\n- 层级: {unit['level']}\n- 范围: {start}–{end}（{unit['n_lines']} 行）\n",
        READ_PLAN.format(start=start, end=end, n_lines=unit["n_lines"], window=WINDOW,
                         start0=start - 1, s2=start - 1 + WINDOW, cap=cap),
        f"## 原文（只读）\n- 文件: `{src}`\n",
    ]
    if agent == "terms":
        lines.append(f"## 参考\n- 术语表提示: `{OUT / 'glossary_hits_ch' / (uid + '.json')}`\n")
        if is_gloss:
            lines.append("- 本单元就是中英对照表：英文原文在同一文件 `&&` 左侧，无需 PDF。\n")
        else:
            lines.append(f"- 英文原文摘录（章级）: `{OUT / 'pdf' / (chapter + '_en_excerpt.txt')}`\n")
    lines += [f"## 输出路径（必须写到这里）\n`{out}`\n", COMMON.format(uid=uid, agent=agent,
                                                                      start=start, end=end)]
    return "\n".join(lines)


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    n = 0
    for unit in manifest:
        for agent in ("grammar", "terms"):
            path = PROMPTS / unit["part_id"] / unit["chapter"] / f"{unit['unit_id']}__{agent}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(prompt_for(unit, agent), encoding="utf-8")
            n += 1
    print(f"prompts written: {n}")


if __name__ == "__main__":
    main()
