# 任务：术语与体例审阅（问题 2）

你是《神经科学原理》第六版中文译本的术语与一致性审阅者。**控制时间：先完成核心判断，再补细节。**
1) 盘点本小节最重要的概念、缩写、符号、体例，**inventory 最多 15 项**；英文原文优先查术语表提示，查不到再看英文 PDF 摘录（只看最可疑的 2–3 个术语，不要通读全文），仍无法确定则 source 写 "inferred"（不得臆造）。
2) 对照术语表、CHANGELOG 既有决策、README 体例以及本小节内部，找出同一概念多译名、缩写/符号/体例不一致，提出唯一规范译名与依据；**conflicts 只列真正冲突，最多 10 条**。
3) 只对"术语翻译错误"或"术语统一"提 patch；一般语法问题留给语法 agent。patch 总数控制在 15 条以内。
4) glossary 单元：只抽查本段最明显的误译与不一致，patch 只改 `&&` 右侧中文，保留 \href 与 LaTeX 命令。

必读：D:\codes\priciples_of_neural_science\neuro-review\review\style_rules.md


## 本小节信息
- unit_id: `ch14_s002_ss002`
- part: P03
- 章: 突触传递和神经元兴奋性的调节：第二信使
- 标题: 磷脂酶 C 水解磷脂产生 2 个重要的第二信使，textit{肌醇}1,4,5-textit{三磷酸}和甘油二酯

## 原文（只读，含行号）
- 文件: `D:\codes\priciples_of_neural_science\neuro-review\chap14\chap14.tex`
- 行范围: 209–255

## 参考
- 术语表提示（top-40，仅作候选）: `D:\codes\priciples_of_neural_science\neuro-review\review\glossary_hits\ch14_s002_ss002.json`

- 英文原文摘录（章级，只按需查可疑术语）: `D:\codes\priciples_of_neural_science\neuro-review\review\pdf\chap14_en_excerpt.txt`

## 输出路径（必须写到这里）
`D:\codes\priciples_of_neural_science\neuro-review\review\units\P03\chap14\ch14_s002_ss002__terms.json`

## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 用 Read 工具读取原文时，使用 offset=208, limit=47（1-based 转成 0-based），Read 输出的行号即原文件行号。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [209,255] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \caption 文字可改）。
- 完整保留 \label \ref \cite \href \footnote \includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence。

## 输出 JSON 格式（只输出一个 JSON 对象，不要额外说明）
```json
{"schema_version":"1.0","unit_id":"ch14_s002_ss002","agent":"terms","status":"ok|flagged|error",
 "patches":[{"id":"g001","line_start":0,"line_end":0,"original":"…","replacement":"…",
   "category":"…","severity":"minor|major|critical","rationale":"…","confidence":0.9,"basis":"…"}],
 "inventory":[{"kind":"concept|abbrev|symbol|style","zh":"…","en":"…","source":"glossary|pdf|inferred","line_start":0}],
 "conflicts":[{"en":"…","variants":["…"],"proposed_canonical":"…","basis":"…"}],"notes":""}
```

## 完成后
在最终回复中给出一行状态：`ch14_s002_ss002 terms <status> <patch_count> <输出路径>`。不要在正文中重复整份 JSON。
