# 全书术语统一执行日志

由 `src/review/apply_canonical.py` 生成。glossary（`chap0/preface.tex`）作为术语权威，本脚本不改写它。

## 已统一

| # | 原译名 | 统一为 | 处数 | 判定 |
|---|---|---|---|---|
| 6 | 谢林顿 | 查尔斯·谢灵顿 | 13 | apply_first_mention |
| 7 | 导电成分 | 传导组件 | 2 | apply |
| 8 | 突触连接特异性 | 连接特异性 | 2 | apply |
| 11 | 放电率 | 激活率 | 124 | apply |
| 15 | 神经胶质细胞 | 胶质细胞 | 130 | apply |
| 22 | 朗飞节点 | 郎飞结 | 1 | apply |
| 25 | 初级躯体感觉皮层 | 初级体感皮层 | 56 | apply |
| 27 | 体感系统 | 躯体感觉系统 | 16 | apply |
| 28 | 牵张受体 | 牵张感受器 | 14 | apply |
| 29 | 下托 | 海马下托 | 4 | apply_context |

## 未执行及原因

| # | 术语 | 判定 | 原因 |
|---|---|---|---|
| 1 | 5-hydroxytryptamine | skip_absent | 0 处出现；缩写体例由 README『尽量不用英文缩写』统辖 |
| 2 | 7q11 23 | skip_absent | 0 处出现 |
| 3 | autism spectrum disorder | skip_absent | 0 处出现 |
| 4 | blood oxygen level dependent | skip_conflict | 与 #05 反向冲突；英文缩写去留应由体例决定，不能双向机械替换 |
| 5 | blood oxygen level-dependent | skip_conflict | 若执行会把『血氧水平依赖』50 处全部改写为带 BOLD 的形式，违反 README 少用缩写 |
| 9 | copy number variation | skip_absent | 0 处出现 |
| 10 | echo planar imaging | skip_absent | 0 处出现 |
| 12 | fmri | skip_meta | 记录的是缩写使用体例，不是术语 |
| 13 | fragile x mental retardation protein | skip_absent | 0 处出现 |
| 14 | functional magnetic resonance imaging | skip_absent | 0 处出现 |
| 16 | hemodynamic response | skip_absent | 0 处出现；括号内『速度慢』是注释不是译名 |
| 17 | henry molaison | skip_meta | 人名排版体例，已见 README 约定 |
| 18 | initial segment | skip_regression | 『轴突起始段』比术语表的『起始段』更精确，改为后者属回退 |
| 19 | italicized proper terms | skip_meta | \textit{} 体例，README 已约定 |
| 20 | messenger rna | skip_absent | 0 处出现 |
| 21 | nerve cell neuron | skip_meta | 记录的是并用规则，不是术语 |
| 23 | one sentence per line | skip_meta | 『每句一行』已见 README 约定 |
| 24 | personality traits | skip_absent | 0 处出现 |
| 26 | sensory modality | skip_absent | 0 处出现 |
| 30 | visual cue | skip_absent | 0 处出现 |
