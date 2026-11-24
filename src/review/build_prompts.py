"""Generate one self-contained instruction file per unit and sub-problem."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"
PROMPTS = OUT / "prompts"

COMMON = """## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 用 Read 工具读取原文时，使用 offset={offset}, limit={limit}（1-based 转成 0-based），Read 输出的行号即原文件行号。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [{start},{end}] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \\caption 文字可改）。
- 完整保留 \\label \\ref \\cite \\href \\footnote \\includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence。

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

GRAMMAR = """# 任务：语法与措辞审阅（问题 1）

你是《神经科学原理》第六版中文译本的逐小节校对者。仅审阅本小节正文中的 8 类错误：
错别字、成分残缺、搭配不当、语序不当、句式杂糅、指代不明、标点误用、术语翻译错误。
术语疑似错误只提出局部修正，**不要决定全书统一译名**（那是术语 agent 的职责）。
inventory 和 conflicts 留空数组即可。

必读：{style}
"""

TERMS = """# 任务：术语与体例审阅（问题 2）

你是《神经科学原理》第六版中文译本的术语与一致性审阅者。**控制时间：先完成核心判断，再补细节。**
1) 盘点本小节最重要的概念、缩写、符号、体例，**inventory 最多 15 项**；英文原文优先查术语表提示，查不到再看英文 PDF 摘录（只看最可疑的 2–3 个术语，不要通读全文），仍无法确定则 source 写 "inferred"（不得臆造）。
2) 对照术语表、CHANGELOG 既有决策、README 体例以及本小节内部，找出同一概念多译名、缩写/符号/体例不一致，提出唯一规范译名与依据；**conflicts 只列真正冲突，最多 10 条**。
3) 只对"术语翻译错误"或"术语统一"提 patch；一般语法问题留给语法 agent。patch 总数控制在 15 条以内。
4) glossary 单元：只抽查本段最明显的误译与不一致，patch 只改 `&&` 右侧中文，保留 \\href 与 LaTeX 命令。

必读：{style}
"""

AGENT_SCHEMA = ("agent", "grammar", "terms")


def prompt_for(unit: dict, agent: str) -> str:
    uid = unit["unit_id"]
    chapter = unit["chapter"]
    src = ROOT / chapter / ("preface.tex" if chapter == "chap0" else chapter + ".tex")
    start, end = unit["start_line"], unit["end_line"]
    common = COMMON.format(uid=uid, agent=agent, offset=start - 1,
                           limit=end - start + 1, start=start, end=end)
    if agent == "grammar":
        head = GRAMMAR.format(style=OUT / "style_rules.md")
    else:
        head = TERMS.format(style=OUT / "style_rules.md")
    glossary = OUT / "glossary_hits" / f"{uid}.json"
    lines = [
        head, "",
        f"## 本小节信息\n- unit_id: `{uid}`\n- part: {unit['part_id']}\n- 章: {unit['chapter_title']}\n- 标题: {unit['heading']}\n",
        f"## 原文（只读，含行号）\n- 文件: `{src}`\n- 行范围: {start}–{end}\n",
    ]
    if agent == "terms":
        lines.append(f"## 参考\n- 术语表提示（top-40，仅作候选）: `{glossary}`\n")
        if chapter == "chap0":
            lines.append("- 本单元本身就是中英对照表：英文原文在同一文件 `&&` 左侧；无需 PDF。\n")
        else:
            lines.append(f"- 英文原文摘录（章级，只按需查可疑术语）: `{OUT / 'pdf' / (chapter + '_en_excerpt.txt')}`\n")
    out = OUT / "units" / unit["part_id"] / chapter / f"{uid}__{agent}.json"
    lines += [f"## 输出路径（必须写到这里）\n`{out}`\n", common]
    return "\n".join(lines)


def main() -> None:
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    n = 0
    for unit in manifest:
        for agent in AGENT_SCHEMA[1:]:
            path = PROMPTS / unit["part_id"] / unit["chapter"] / f"{unit['unit_id']}__{agent}.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(prompt_for(unit, agent), encoding="utf-8")
            n += 1
    print(f"prompts written: {n}")


if __name__ == "__main__":
    main()
