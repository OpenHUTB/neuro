# ch09_s005 审阅改动

- 章：chap09 / 膜电位和神经元的被动电特性
- 小节：神经元的功能特性可以表示为等效回路
- 原文件行：476–711

## 第 496 行 — 成分残缺（minor）
- 改前：`电容以法拉（F）为单位测量，电荷以库仑测量（其中 96,500 库仑的一价离子相当于 1 摩尔该离子）。`
- 改后：`电容以法拉（F）为单位测量，电荷以库仑为单位测量（其中 96,500 库仑的一价离子相当于 1 摩尔该离子）。`
- 理由：The parallel clause earlier in the same sentence is 电容以法拉（F）为单位测量; "以库仑测量" lacks 为单位 and breaks the parallel structure.
- 依据：style_rules 一.2; 同句“以法拉（F）为单位测量”平行结构 / grammar

## 第 523 行 — 术语翻译错误（major）
- 改前：`		这可以用细胞来表示。`
- 改后：`		这可以用电池来表示。`
- 理由：Same battery/cell confusion inside the figure caption; the caption describes the circuit symbol for an electromotive force.
- 依据：style_rules 一.8; 图注下一行“细胞$E_\text{K}$与导体$\gamma_K$串联”指同一电压源 / grammar

## 第 524 行 — 术语翻译错误（major）
- 改前：`		在该回路中，细胞$E_\text{K}$与导体$\gamma_K$串联，代表\ce{K+}通道的电导。`
- 改后：`		在该回路中，电池$E_\text{K}$与导体$\gamma_K$串联，代表\ce{K+}通道的电导。`
- 理由：图注描述回路元件：$E_\text{K}$ 为电压源符号，应称电池；与正文统一。
- 依据：图注与正文互证（第515、562行） / terms

## 第 549 行 — 语序不当（minor）
- 改前：`它决定了离子电流的方向和（连同电导）它的大小。`
- 改后：`它（连同电导）决定了离子电流的方向和大小。`
- 理由：The parenthetical 连同电导 is inserted inside the object and a second 它 repeats the subject, so the sentence stumbles; moving the parenthetical after the subject gives one clean predicate.
- 依据：style_rules 一.4; 同段 548 行“（$V_m - E_\text{K}$）称为电化学驱动力” / grammar

## 第 555 行 — 语序不当（minor）
- 改前：`在这个等效回路中，所有 \ce{K+} 通道的总电导（$g_\text{K}$），即细胞膜在静息状态下的 \ce{K+} 电导，等于静息 \ce{K+} 通道数（$N_\text{K}$）乘以个体的电导 \ce{K+}通道（$\gamma_K$）：`
- 改后：`在这个等效回路中，所有 \ce{K+} 通道的总电导（$g_\text{K}$），即细胞膜在静息状态下的 \ce{K+} 电导，等于静息 \ce{K+} 通道数（$N_\text{K}$）乘以单个 \ce{K+} 通道的电导（$\gamma_K$）：`
- 理由：The attributive 个体的电导 is placed before 通道, yielding "the conductance K+ channel"; the head noun must be 电导 and 单个 K+ 通道 its modifier.
- 依据：style_rules 一.4; 对照 555 行公式 $g_\text{K} = N_\text{K} \times \gamma_K$ / grammar

## 第 562 行 — 术语翻译错误（major）
- 改前：`由于此等效回路中的细胞仅取决于 \ce{K+} 的浓度梯度，而与 \ce{K+} 通道的数量无关，因此其值为 \ce{K+} 的平衡电位 $E_\text{K}$。`
- 改后：`由于此等效回路中的电池仅取决于 \ce{K+} 的浓度梯度，而与 \ce{K+} 通道的数量无关，因此其值为 \ce{K+} 的平衡电位 $E_\text{K}$。`
- 理由：What depends only on the K+ gradient is the battery (voltage source) of the circuit, whose value is $E_\text{K}$; a biological cell cannot be said to "take the value" of an equilibrium potential.
- 依据：style_rules 一.8; 同句末“其值为 \ce{K+} 的平衡电位 $E_\text{K}$” / grammar

## 第 573 行 — 成分残缺（minor）
- 改前：`在神经元的一个小区域中，细胞外和细胞质电阻可以近似为短路，即 0 电阻导体。`
- 改后：`在神经元的一个小区域中，细胞外液和细胞质的电阻可以近似为短路，即 0 电阻导体。`
- 理由："细胞外" alone lacks its head noun (the preceding sentence says 细胞外液), and 电阻 needs 的 after a two-item coordinate modifier to read as a noun phrase.
- 依据：style_rules 一.2; 572 行“细胞外液和细胞质都是良导体” / grammar

## 第 602 行 — 术语翻译错误（major）
- 改前：`	例如，在\ce{K+}分支中，总电位差是细胞$E_\text{K}$和欧姆定律给出的跨越$ g_\text{K} $的压降之和（$ V_m = I_\text{K} / g_\text{K} $）：`
- 改后：`	例如，在\ce{K+}分支中，总电位差是电池$E_\text{K}$和欧姆定律给出的跨越$ g_\text{K} $的压降之和（$ V_m = I_\text{K} / g_\text{K} $）：`
- 理由：The branch voltage is the sum of the battery $E_\text{K}$ and the ohmic drop across $g_\text{K}$; the element is a battery, not a cell.
- 依据：style_rules 一.8; 同句公式 $V_m = E_\text{K} + I_\text{K}/g_\text{K}$ / grammar

## 第 637 行 — 搭配不当（minor）
- 改前：`	如果我们现在用等式~\ref{eq:9_ionic_current_Na}、\ref{eq:9_ionic_current_K}、\ref{eq:9_ionic_current_Cl}代替等式~\ref{eq:9_three_sets}~中的$ I_\text{Na} $、$ I_\text{K} $ 和 $ I_\text{Cl} $，乘以并重新排列，我们得到以下表达式：`
- 改后：`	如果我们现在用等式~\ref{eq:9_ionic_current_Na}、\ref{eq:9_ionic_current_K}、\ref{eq:9_ionic_current_Cl}代替等式~\ref{eq:9_three_sets}~中的$ I_\text{Na} $、$ I_\text{K} $ 和 $ I_\text{Cl} $，展开并重新排列，我们得到以下表达式：`
- 理由："Multiply out and rearrange" means 展开（乘开）并重新整理, not 乘以; "乘以" requires an object and leaves the verb phrase incomplete.
- 依据：style_rules 一.3; 紧接的 eq:9_rearrange_three 即展开后的表达式 / grammar

## 第 643 行 — 术语翻译错误（major）
- 改前：`	\quad \quad 求解$V_m$，我们得到了静息膜电位的方程，该方程用膜电导$ g $和细胞$ E $表示：`
- 改后：`	\quad \quad 求解$V_m$，我们得到了静息膜电位的方程，该方程用膜电导$ g $和电池$ E $表示：`
- 理由：The resting potential is expressed in terms of membrane conductances $g$ and battery potentials $E$; "细胞" is the battery/cell confusion again.
- 依据：style_rules 一.8; 同段 644-654 行公式中 $E$ 为各离子的电压源 / grammar

## 第 658 行 — 术语翻译错误（major）
- 改前：`	\quad \quad 等式~\ref{eq:9_resting_membrance_potential}~表明$V_m$接近电导较大的离子细胞的值。`
- 改后：`	\quad \quad 等式~\ref{eq:9_resting_membrance_potential}~表明$V_m$接近电导较大的离子电池的值。`
- 理由：$V_m$ approaches the equilibrium potential of the ion whose conductance dominates, i.e. the value of that ion's battery.
- 依据：style_rules 一.8; 665 行同义表述“\ce{Na+}细胞比\ce{K+}和\ce{Cl-}细胞重要得多”属同一误译 / grammar

## 第 664 行 — 搭配不当（minor）
- 改前：`	\quad \quad 如果我们将$ g_\text{Na} $的这个新值替换为等式~\ref{eq:9_resting_membrance_potential}并求解$V_{m'}$，则得到+48 毫伏。`
- 改后：`	\quad \quad 如果我们将$ g_\text{Na} $的这个新值代入等式~\ref{eq:9_resting_membrance_potential}并求解$V_{m'}$，则得到+48 毫伏。`
- 理由：Substituting a value into an equation is 代入（方程）, not 替换为等式; "替换为" would mean replacing the equation itself.
- 依据：style_rules 一.3; 上下文为把新的 $g_\text{Na}$ 值代入 eq:9_resting_membrance_potential 求解 / grammar

## 第 684 行 — 错别字（minor）
- 改前：`		在稳态条件下，被动 \ce{Na+} 和 \ce{K+} 电流由 \ce{Na-}和\ce{K+} 泵驱动的主动 \ce{Na+} 和 \ce{K+} 通量（$I_\text{Na}'$ 和 $I_\text{K}'$）平衡。`
- 改后：`		在稳态条件下，被动 \ce{Na+} 和 \ce{K+} 电流由 \ce{Na+}-\ce{K+} 泵驱动的主动 \ce{Na+} 和 \ce{K+} 通量（$I_\text{Na}'$ 和 $I_\text{K}'$）平衡。`
- 理由：Sodium is a cation; "\ce{Na-}" is a sign typo for \ce{Na+}, and the pump name elsewhere in the section is written \ce{Na+}-\ce{K+} 泵.
- 依据：style_rules 一.1; 578 行“\ce{Na+}-\ce{K+} 泵” / grammar

## 第 685 行 — 成分残缺（minor）
- 改前：`		活性 \ce{Na+} 通量（$I_\text{Na}'$）活性 \ce{K+} 通量 $I_\text{K}'$ 高 50\%，因为 \ce{Na+}-\ce{K+} 泵每向细胞输送 2 个 \ce{K+}，就会输送 3 个 \ce{Na+}。`
- 改后：`		活性 \ce{Na+} 通量（$I_\text{Na}'$）比活性 \ce{K+} 通量 $I_\text{K}'$ 高 50\%，因为 \ce{Na+}-\ce{K+} 泵每向细胞输送 2 个 \ce{K+}，就会输送 3 个 \ce{Na+}。`
- 理由：The comparative predicate 高 50\% later in the sentence has no 比; without it the two clauses are simply juxtaposed and the comparison is ungrammatical.
- 依据：style_rules 一.2; 同句末尾“比 $ I_\text{K} $ 大 50\%” / grammar

## 第 706 行 — 术语翻译错误（major）
- 改前：`	\caption{\ce{Na+}、\ce{K+}和\ce{Cl-}静息通道可以简化为单个电导和细胞。`
- 改后：`	\caption{\ce{Na+}、\ce{K+}和\ce{Cl-}静息通道可以简化为单个电导和电池。`
- 理由：Figure 9-9 collapses the three resting channels into one conductance and one battery; "细胞" is the same battery/cell error.
- 依据：style_rules 一.8; 同图注“总膜电导（$ g_r $）……静息电位细胞（$ E_r $）” / grammar

## 第 515 行 — 术语翻译错误（major）
- 改前：`如图~\ref{fig:9_6}~所示，该细胞的电动势由 $E_\text{K}$ 给出，即 \ce{K+} 的能斯特电位。`
- 改后：`如图~\ref{fig:9_6}~所示，该电池的电动势由 $E_\text{K}$ 给出，即 \ce{K+} 的能斯特电位。`
- 理由：电动势的载体是电池（电动势源），非细胞；与第514行统一。
- 依据：内部一致（第514行“电位源称为电动势”） / terms

## 第 554 行 — 术语统一（major）
- 改前：`细胞膜有许多静止的 \ce{K+} 通道，所有这些通道都可以组合成一个由与细胞串联的导体组成的等效回路元件。`
- 改后：`细胞膜有许多静息的 \ce{K+} 通道，所有这些通道都可以组合成一个由与电池串联的导体组成的等效回路元件。`
- 理由：resting 在本节多作“静息”（静息电位、静息状态），此处“静止”应统一为“静息”；同句“细胞”为电池误译。
- 依据：style_rules 第五节（同一英文多译名须统一）+ 本节“静息”主用译法 / terms

## 第 567 行 — 术语统一（minor）
- 改前：`如图~\ref{fig:9_7}~所示，由于 \ce{K+}、\ce{Na+} 和 \ce{Cl-} 通道占静止细胞中通过细胞膜的大部分被动离子电流，我们可以通过将这 3 种通路合并到神经元的简单等效回路中来计算静息电位。`
- 改后：`如图~\ref{fig:9_7}~所示，由于 \ce{K+}、\ce{Na+} 和 \ce{Cl-} 通道占静息细胞中通过细胞膜的大部分被动离子电流，我们可以通过将这 3 种通路合并到神经元的简单等效回路中来计算静息电位。`
- 理由：resting cell 应作“静息细胞”，与本节“静息电位/静息状态”一致；“静止”不用于该概念。
- 依据：style_rules 第五节 + 本节术语一致性 / terms

## 第 668 行 — 术语统一（minor）
- 改前：`	在极限范围内，如果一个离子的电导远大于其他离子的电导，则$V_m$接近该离子的能斯特势值。`
- 改后：`	在极限范围内，如果一个离子的电导远大于其他离子的电导，则$V_m$接近该离子的能斯特电位值。`
- 理由：Nernst potential 本节作“能斯特电位”，此处“能斯特势”为唯一异形，统一。
- 依据：style_rules 第五节 + 本节第515、522、526行 / terms
