# ch09_s004 审阅改动

- 章：chap09 / 膜电位和神经元的被动电特性
- 小节：不同离子对静息膜电位的贡献可以通过textit{戈德曼方程}量化
- 原文件行：415–475

## 第 420 行 — 搭配不当（minor）
- 改前：`衡量离子穿过膜的容易程度的一种方便的测量方法是膜对该离子的\textit{渗透率}（P），其单位是速度 （厘米每秒）。`
- 改后：`衡量离子穿过膜的容易程度的一种方便的度量是膜对该离子的\textit{渗透率}（P），其单位是速度（厘米每秒）。`
- 理由：Permeability is a quantity/measure, not a measuring method; the subject-predicate-object collocation "测量方法是渗透率" is ill-formed, and the next sentence already refers back to it as "该度量".
- 依据：style_rules 一.3 (搭配不当); internal reference to 该度量 on line 421 / grammar

## 第 421 行 — 指代不明（minor）
- 改前：`该度量类似于扩散常数的度量，它决定了由局部浓度梯度驱动的溶液中溶质运动的速率。`
- 改后：`该度量类似于扩散常数，后者决定了由局部浓度梯度驱动的溶液中溶质运动的速率。`
- 理由："它" sits between 该度量 (permeability) and 扩散常数, so the antecedent is ambiguous; only the diffusion constant determines the rate of solute movement. "后者" plus removal of the redundant 的度量 makes the reference explicit.
- 依据：style_rules 一.6 (指代不明); physiology: diffusion coefficient governs solute flux / grammar

## 第 439 行 — 搭配不当（minor）
- 改前：`它指出离子种类的浓度越大，其膜渗透性越大，其对确定膜电位的贡献就越大。`
- 改后：`它指出某种离子的浓度越大，其膜渗透性越大，其对确定膜电位的贡献就越大。`
- 理由："离子种类的浓度" mismatches modifier and head noun; the intended subject is the concentration of a given ion species.
- 依据：style_rules 一.3 (搭配不当); parallel wording 其膜渗透性越大 其对...贡献就越大 / grammar

## 第 449 行 — 搭配不当（minor）
- 改前：`他们测量了膜电位的变化以响应细胞外 \ce{Na+}、\ce{Cl-} 和 \ce{K+} 浓度的系统变化。`
- 改后：`他们测量了膜电位对细胞外 \ce{Na+}、\ce{Cl-} 和 \ce{K+} 浓度系统变化的响应。`
- 理由："测量了……变化以响应……变化" is a calque of "measured ... in response to"; two 变化 with "以响应" makes the predicate chain ungrammatical in Chinese. Recoding as "对……的响应" is idiomatic and keeps all \ce commands.
- 依据：style_rules 一.3 (搭配不当) / grammar

## 第 450 行 — 成分残缺（minor）
- 改前：`他们发现，如果在细胞外浓度改变后不久（在内部离子浓度改变之前）测量$V_m$，[\ce{K+}]$_o$ 对静息电位有很强的影响，[\ce{Cl-}]$_o$ 有中等影响，[\ce{Na+}]$_o$ 影响不大。`
- 改后：`他们发现，如果在细胞外离子浓度改变后不久（在内部离子浓度改变之前）测量$V_m$，[\ce{K+}]$_o$ 对静息电位有很强的影响，[\ce{Cl-}]$_o$ 有中等影响，[\ce{Na+}]$_o$ 影响不大。`
- 理由："细胞外浓度" lacks the head noun; the same line later says 内部离子浓度, so the modifier 离子 is required for parallelism and clarity.
- 依据：style_rules 一.2 (成分残缺); parallel 内部离子浓度 on line 450 / grammar

## 第 451 行 — 术语翻译错误（minor）
- 改前：`使用以下渗透率比率，可以通过\textit{戈德曼方程}精准拟合静止膜的数据：`
- 改后：`使用以下渗透率比率，可以通过\textit{戈德曼方程}精准拟合静息膜的数据：`
- 理由："静止膜" is not a physiological term; the resting membrane is 静息膜, consistent with 静息电位 used throughout this section.
- 依据：style_rules 一.8; 静息电位/静息膜电位 usage on lines 416, 450 / grammar

## 第 457 行 — 搭配不当（minor）
- 改前：`在这一点上，如果假设一组完全不同的渗透率比，则$V_m$随外部离子浓度的变化最合适：`
- 改后：`在这一点上，如果假设一组完全不同的渗透率比，则$V_m$随外部离子浓度变化的拟合效果最好：`
- 理由：What is "最合适" is the fit, not the change of $V_m$; "变化最合适" mismatches subject and predicate.
- 依据：style_rules 一.3 (搭配不当); context 通过戈德曼方程精准拟合 on line 451 / grammar
