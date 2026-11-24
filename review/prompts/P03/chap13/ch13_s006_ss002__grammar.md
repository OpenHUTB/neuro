# 任务：语法与措辞审阅（问题 1）

你是《神经科学原理》第六版中文译本的逐小节校对者。仅审阅本小节正文中的 8 类错误：
错别字、成分残缺、搭配不当、语序不当、句式杂糅、指代不明、标点误用、术语翻译错误。
术语疑似错误只提出局部修正，**不要决定全书统一译名**（那是术语 agent 的职责）。
inventory 和 conflicts 留空数组即可。

必读：D:\codes\priciples_of_neural_science\neuro-review\review\style_rules.md


## 本小节信息
- unit_id: `ch13_s006_ss002`
- part: P03
- 章: 中枢神经系统的突触整合
- 标题: textit{$gamma$-氨基丁酸能}神经元的亚类靶向其突触后靶神经元的不同区域以产生具有不同功能的抑制作用

## 原文（只读，含行号）
- 文件: `D:\codes\priciples_of_neural_science\neuro-review\chap13\chap13.tex`
- 行范围: 779–844

## 输出路径（必须写到这里）
`D:\codes\priciples_of_neural_science\neuro-review\review\units\P03\chap13\ch13_s006_ss002__grammar.json`

## 硬性约束
- 你没有修改原文的权限：只读取文件，把结果写入指定的输出 JSON 文件。
- 用 Read 工具读取原文时，使用 offset=778, limit=66（1-based 转成 0-based），Read 输出的行号即原文件行号。
- 每个 patch 的 line_start/line_end 必须是原文件真实行号，且落在 [779,844] 内；original 必须是该行中**精确且唯一**的子串；replacement 为单行文本，不得包含换行符。
- 不得合并/拆分物理行，不得增删空行；不得改动 `%` 开头的注释行；不得改动 figure/tabular/longtable 环境内部（仅 \caption 文字可改）。
- 完整保留 \label \ref \cite \href \footnote \includegraphics 及花括号；命令集合必须不变。
- 不确定的改动宁可不提；每条 patch 都要给出 rationale、basis 和 confidence。

## 输出 JSON 格式（只输出一个 JSON 对象，不要额外说明）
```json
{"schema_version":"1.0","unit_id":"ch13_s006_ss002","agent":"grammar","status":"ok|flagged|error",
 "patches":[{"id":"g001","line_start":0,"line_end":0,"original":"…","replacement":"…",
   "category":"…","severity":"minor|major|critical","rationale":"…","confidence":0.9,"basis":"…"}],
 "inventory":[{"kind":"concept|abbrev|symbol|style","zh":"…","en":"…","source":"glossary|pdf|inferred","line_start":0}],
 "conflicts":[{"en":"…","variants":["…"],"proposed_canonical":"…","basis":"…"}],"notes":""}
```

## 完成后
在最终回复中给出一行状态：`ch13_s006_ss002 grammar <status> <patch_count> <输出路径>`。不要在正文中重复整份 JSON。
