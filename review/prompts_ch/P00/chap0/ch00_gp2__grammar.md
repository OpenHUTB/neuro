# 任务：整章语法与措辞审阅（问题 1）

你是《神经科学原理》第六版中文译本的逐章校对者。本章只有一个审阅单元，覆盖原文一个完整文件。
仅审阅 8 类错误：错别字、成分残缺、搭配不当、语序不当、句式杂糅、指代不明、标点误用、术语翻译错误。
术语疑似错误只提出局部修正，**不要决定全书统一译名**（那是术语 agent 的职责）。
inventory 和 conflicts 留空数组即可。

必读：D:\codes\priciples_of_neural_science\neuro-review\review\style_rules.md


## 本章信息
- unit_id: `ch00_gp2`
- part: P00
- 章: 专用名词中英对照表
- 层级: glossary
- 范围: 2653–5302（2650 行）

## 阅读方式（本章较大，必须读完）
- 原文范围：第 2653–5302 行，共 2650 行。**必须分窗读完全部范围，不要只读开头就下结论。**
- 每窗 300 行，顺序推进：Read(offset=2652, limit=300)，然后 offset=2952, limit=300，依此类推，直到覆盖第 5302 行。
- Read 的 offset 是 0-based 行偏移，输出左侧数字即原文件 1-based 行号；patch 的行号一律用这个数字。
- 建议边读边记候选问题（行号 + 原文片段），全部读完后统一输出一份 JSON。
- 本章问题可能较多，patches 控制在 40 条以内，优先 major / critical。

## 原文（只读）
- 文件: `D:\codes\priciples_of_neural_science\neuro-review\chap0\preface.tex`

## 输出路径（必须写到这里）
`D:\codes\priciples_of_neural_science\neuro-review\review\units_ch\P00\chap0\ch00_gp2__grammar.json`

## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [2653,5302] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \caption 文字可改）。
- 完整保留 \label \ref \cite \href \footnote \includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence（≥0.6 才会被采纳）。
- 只报本章范围内的问题；同一错误只报一次；已在 `% TODO` 注释中标注的争议点不要重复报。

## 输出 JSON 格式（只输出一个 JSON 对象，不要额外说明）
```json
{"schema_version":"1.0","unit_id":"ch00_gp2","agent":"grammar","status":"ok|flagged|error",
 "patches":[{"id":"g001","line_start":0,"line_end":0,"original":"…","replacement":"…",
   "category":"…","severity":"minor|major|critical","rationale":"…","confidence":0.9,"basis":"…"}],
 "inventory":[{"kind":"concept|abbrev|symbol|style","zh":"…","en":"…","source":"glossary|pdf|inferred","line_start":0}],
 "conflicts":[{"en":"…","variants":["…"],"proposed_canonical":"…","basis":"…"}],"notes":""}
```

## 完成后
在最终回复中给出一行状态：`ch00_gp2 grammar <status> <patch_count> <输出路径>`。不要在正文中重复整份 JSON。
