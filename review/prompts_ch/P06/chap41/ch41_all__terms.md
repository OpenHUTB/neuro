# 任务：整章术语与体例审阅（问题 2）

你是《神经科学原理》第六版中文译本的术语与一致性审阅者。本章只有一个审阅单元。
1) 盘点本章最重要的概念、缩写、符号、体例，**inventory 15–40 项**，覆盖本章核心术语；英文原文优先查术语表提示，查不到再看英文 PDF 摘录（只看最可疑的若干术语，不要通读），仍无法确定则 source 写 "inferred"（不得臆造）。
2) 对照术语表、CHANGELOG 既有决策、README 体例以及本章内部，找出同一概念多译名、缩写/符号/体例不一致，提出唯一规范译名与依据；**conflicts 最多 20 条**。
3) 只对"术语翻译错误"或"术语统一"提 patch；一般语法问题留给语法 agent。patch 按"同一术语全章一致"批量处理，总数控制在 40 条以内。
4) 术语表单元：只改 `&&` 右侧中文，保留 \href 与 LaTeX 命令；同一缩写全段统一。

必读：D:\codes\priciples_of_neural_science\neuro-review\review\style_rules.md


## 本章信息
- unit_id: `ch41_all`
- part: P06
- 章: 下丘脑：生存的自动控制、激素控制和行为控制
- 层级: chapter
- 范围: 1–1385（1385 行）

## 阅读方式（本章较大，必须读完）
- 原文范围：第 1–1385 行，共 1385 行。**必须分窗读完全部范围，不要只读开头就下结论。**
- 每窗 300 行，顺序推进：Read(offset=0, limit=300)，然后 offset=300, limit=300，依此类推，直到覆盖第 1385 行。
- Read 的 offset 是 0-based 行偏移，输出左侧数字即原文件 1-based 行号；patch 的行号一律用这个数字。
- 建议边读边记候选问题（行号 + 原文片段），全部读完后统一输出一份 JSON。
- 本章问题可能较多，patches 控制在 40 条以内，优先 major / critical。

## 原文（只读）
- 文件: `D:\codes\priciples_of_neural_science\neuro-review\chap41\chap41.tex`

## 参考
- 术语表提示: `D:\codes\priciples_of_neural_science\neuro-review\review\glossary_hits_ch\ch41_all.json`

- 英文原文摘录（章级）: `D:\codes\priciples_of_neural_science\neuro-review\review\pdf\chap41_en_excerpt.txt`

## 输出路径（必须写到这里）
`D:\codes\priciples_of_neural_science\neuro-review\review\units_ch\P06\chap41\ch41_all__terms.json`

## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [1,1385] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \caption 文字可改）。
- 完整保留 \label \ref \cite \href \footnote \includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence（≥0.6 才会被采纳）。
- 只报本章范围内的问题；同一错误只报一次；已在 `% TODO` 注释中标注的争议点不要重复报。

## 输出 JSON 格式（只输出一个 JSON 对象，不要额外说明）
```json
{"schema_version":"1.0","unit_id":"ch41_all","agent":"terms","status":"ok|flagged|error",
 "patches":[{"id":"g001","line_start":0,"line_end":0,"original":"…","replacement":"…",
   "category":"…","severity":"minor|major|critical","rationale":"…","confidence":0.9,"basis":"…"}],
 "inventory":[{"kind":"concept|abbrev|symbol|style","zh":"…","en":"…","source":"glossary|pdf|inferred","line_start":0}],
 "conflicts":[{"en":"…","variants":["…"],"proposed_canonical":"…","basis":"…"}],"notes":""}
```

## 完成后
在最终回复中给出一行状态：`ch41_all terms <status> <patch_count> <输出路径>`。不要在正文中重复整份 JSON。
