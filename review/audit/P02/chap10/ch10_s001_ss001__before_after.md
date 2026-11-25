# ch10_s001_ss001 审阅改动

- 章：chap10 / 传播信号：动作电位
- 小节：使用电压钳记录通过电压门控通道的钠电流和钾电流
- 原文件行：51–251

## 第 72 行 — 搭配不当（minor）
- 改前：`因此，为保持膜电位恒定而必须由电压钳产生的电流量可直接测量通过电压门控通道的电流（文本框~\ref{box:10_1}）。`
- 改后：`因此，为保持膜电位恒定而必须由电压钳产生的电流量可直接用于测量通过电压门控通道的电流（文本框~\ref{box:10_1}）。`
- 理由：Subject "电流量" cannot take "测量…电流" as predicate; add "用于" so the measured quantity serves as the means of measurement.
- 依据：现代汉语动宾搭配；量词性主语不能直接作"测量"的施事 / grammar

## 第 82 行 — 搭配不当（minor）
- 改前：`	通过使用负反馈放大器，电压钳能够将正确量的电流传递到细胞膜上，以快速将膜步进到恒定的预定电位。`
- 改后：`	通过使用负反馈放大器，电压钳能够将正确量的电流传递到细胞膜上，以快速将膜电位阶跃到恒定的预定电位。`
- 理由："步进" is a hardware/stepper term and does not collocate with "膜" in electrophysiology; the object of stepping is the membrane potential, and "阶跃" is the standard verb.
- 依据：电生理学常用"电压阶跃/阶跃到"；本段下文亦用"电压步骤""电压阶跃" / grammar

## 第 87 行 — 语序不当（minor）
- 改前：`	\quad \quad 当\ce{Na+}通道响应于中等的去极化电压步骤而打开时，会产生内向离子电流，因为 \ce{Na+} 通过其电化学驱动力驱动通过这些通道。`
- 改后：`	\quad \quad 当\ce{Na+}通道响应于中等的去极化电压步骤而打开时，会产生内向离子电流，因为 \ce{Na+} 受其电化学驱动力驱动而通过这些通道。`
- 理由："通过…驱动力驱动通过…" produces two conflicting predicates on the same subject; recast as passive "受…驱动而通过", which matches the causal clause.
- 依据：原句两个"通过"语义冲突，主谓宾关系混乱 / grammar

## 第 110 行 — 术语翻译错误（major）
- 改前：`	\quad \quad 如图~\ref{fig:10_2}B~所示，如果移液管被密封在细胞上，并且膜下的贴片被抽吸脉冲破裂，则结果是“全细胞膜片钳”记录，其中细胞的细胞内电压由膜片钳放大器控制，并且测量流过整个细胞膜的电流。`
- 改后：`	\quad \quad 如图~\ref{fig:10_2}B~所示，如果移液管被密封在细胞上，并且膜下的膜片被抽吸脉冲破裂，则结果是“全细胞膜片钳”记录，其中细胞的细胞内电压由膜片钳放大器控制，并且测量流过整个细胞膜的电流。`
- 理由："贴片" (SMD component) is a wrong rendering of "patch"; the same caption set uses "膜片" on line 107, and "膜片钳" elsewhere in the section.
- 依据：patch = 膜片；本节 107 行"移液器密封的膜片"、标题"膜片钳" / grammar

## 第 111 行 — 标点误用（minor）
- 改前：`	全细胞膜片钳记录允许在神经元的小细胞体中进行电压钳测量，并被广泛用于研究细胞培养，脑切片制备以及最近的体内神经元的电生理特性。`
- 改后：`	全细胞膜片钳记录允许在神经元的小细胞体中进行电压钳测量，并被广泛用于研究细胞培养、脑切片制备以及最近的体内神经元的电生理特性。`
- 理由：Coordinate items in a list must be separated by 顿号, not 逗号; the following "以及" confirms a three-item enumeration.
- 依据：《标点符号用法》并列词语之间用顿号 / grammar

## 第 137 行 — 标点误用（major）
- 改前：`当 $V_m$ 不变时，$Q_m$ 恒定，没有电容电流（$\Delta Q_m / \Delta t）$流动。`
- 改后：`当 $V_m$ 不变时，$Q_m$ 恒定，没有电容电流（$\Delta Q_m / \Delta t$）流动。`
- 理由：The full-width closing parenthesis sits inside the math delimiters, so the formula renders as "\Delta Q_m / \Delta t）" and the outer sentence parenthesis is unclosed; move the closing parenthesis after the closing $.
- 依据：括号必须成对且不得跨入数学环境 / grammar

## 第 163 行 — 成分残缺（major）
- 改前：`		在存在阻断 \ce{Na+} 电流的\textit{河豚毒素}或存在阻断 \ce{K+} 电流的\textit{四乙铵}的情况下使细胞去极化，显示减去后的纯 \ce{K+} 和 \ce{Na+} 电流（分别为 $I_\text{K}$ 和 $I_\text{Na}$） $I_c$ 和 $I_l$。`
- 改后：`		在存在阻断 \ce{Na+} 电流的\textit{河豚毒素}或存在阻断 \ce{K+} 电流的\textit{四乙铵}的情况下使细胞去极化，显示减去后的纯 \ce{K+} 和 \ce{Na+} 电流（分别为 $I_\text{K}$ 和 $I_\text{Na}$），即扣除 $I_c$ 和 $I_l$ 之后的结果。`
- 理由：The trailing "$I_c$ 和 $I_l$" has no predicate or connective and dangles after a closed parenthesis; it should state that $I_c$ and $I_l$ were removed.
- 依据：图注原意：给药分离后扣除电容电流与漏电流所得的纯电流 / grammar

## 第 182 行 — 术语翻译错误（major）
- 改前：`\textit{霍奇金}和\textit{赫胥黎}通过改变沐浴液中的离子实现了这种分离。`
- 改后：`\textit{霍奇金}和\textit{赫胥黎}通过改变浴液中的离子实现了这种分离。`
- 理由："沐浴液" means shower gel; the bathing solution in electrophysiology is "浴液" (also 细胞外液).
- 依据：bath solution = 浴液/ bathing solution；"沐浴液"为日用化学品 / grammar

## 第 185 行 — 句式杂糅（major）
- 改前：`河豚毒素是一种来自太平洋河豚的毒药，在纳摩尔浓度范围内具有非常高的效力，可阻断电压门控 \ce{Na+} 通道（从作为日本生鱼片美味河豚食用的河豚鱼中，如果处理不当，摄入几毫克河豚毒素就可能致命）。`
- 改后：`河豚毒素是一种来自太平洋河豚的毒药，在纳摩尔浓度范围内具有非常高的效力，可阻断电压门控 \ce{Na+} 通道（在日本，河豚被视为生鱼片美味；如果处理不当，摄入几毫克河豚毒素就可能致命）。`
- 理由："从…中" opens a prepositional phrase that never receives a predicate, then a conditional clause is spliced on; split into a complete statement plus the conditional clause.
- 依据：两个句式（"从…中"与"如果…就…"）硬拼，介词短语悬空 / grammar

## 第 198 行 — 句式杂糅（minor）
- 改前：`他们发现 \ce{Na+} 和 \ce{K+} 电流随着膜电位的梯度函数而变化。`
- 改后：`他们发现 \ce{Na+} 和 \ce{K+} 电流作为膜电位的函数而变化。`
- 理由："随着…的梯度函数而变化" fuses "随着…变化" with "…的函数"; the intended meaning is "as a function of membrane potential".
- 依据：英文原文 as a function of membrane potential / grammar

## 第 203 行 — 成分残缺（minor）
- 改前：`正至 +55 毫伏，\ce{Na+} 电流反转方向并向外。`
- 改后：`在 +55 毫伏以上，\ce{Na+} 电流反转方向并向外。`
- 理由："正至" is not a valid Chinese phrase (missing 在/于 and the comparative sense); the clause needs a full locative expression.
- 依据：与上句"当膜电位为 +55 毫伏时…为 0"构成区间表述 / grammar

## 第 210 行 — 语序不当（minor）
- 改前：`		左：随着渐进去极化，电压钳位膜 \ce{K+} 电流单调增加，因为 $g_\text{K}$ 和（$V_m – E_\text{K}$），\ce{K+} 的驱动力，随着去极化的增加而增加。`
- 改后：`		左：随着渐进去极化，电压钳位膜 \ce{K+} 电流单调增加，因为 $g_\text{K}$ 和 \ce{K+} 的驱动力（$V_m – E_\text{K}$）都随着去极化的增加而增加。`
- 理由：The appositive "\ce{K+} 的驱动力" is inserted after a comma between the two coordinated subjects, breaking the "和…都…" structure; move it into the second conjunct with the formula as its parenthesis.
- 依据：并列主语被插入语割裂 / grammar

## 第 213 行 — 搭配不当（minor）
- 改前：`		右图：起初，由于 $g_\text{Na}$ 的增加，\ce{Na+} 电流变得越来越向内，去极化也越来越大。`
- 改后：`		右图：起初，由于 $g_\text{Na}$ 的增加，\ce{Na+} 电流变得越来越向内，去极化程度也越来越大。`
- 理由："去极化" is a process, not a magnitude; it needs the head noun "程度" to collocate with "大".
- 依据："程度"与"大"搭配；"去极化"本身无大小 / grammar

## 第 223 行 — 语序不当（minor）
- 改前：`第二个因素是对 \ce{Na+} （$V_m − E_{\text{Na}}$）或 \ce{K+}（$V_m − E_\text{K}$）的电化学驱动力。`
- 改后：`第二个因素是对 \ce{Na+} 的电化学驱动力（$V_m − E_{\text{Na}}$）或对 \ce{K+} 的电化学驱动力（$V_m − E_\text{K}$）。`
- 理由：The formula is wedged between the preposition and its object ("对 \ce{Na+} （公式）…驱动力"), separating the modifier from the head noun; place each formula after its head noun.
- 依据：定语与中心语被插入的括号内容隔断 / grammar

## 第 241 行 — 句式杂糅（minor）
- 改前：`由于 $g_\text{Na}$ 和 $g_\text{K}$ 随着电压急剧增加，因此随着膜变得更为正向， $I_\text{Na}$ 和 $I_\text{K}$ 的幅度最初都会增加。`
- 改后：`因为 $g_\text{Na}$ 和 $g_\text{K}$ 随着电压急剧增加，所以随着膜变得更为正向，$I_\text{Na}$ 和 $I_\text{K}$ 的幅度最初都会增加。`
- 理由："由于…因此…" duplicates the causal connective and is a classic mixed construction; use one pair "因为…所以…" and drop the stray space after the comma.
- 依据：关联词"由于"与"因此"不能成对使用 / grammar

## 第 246 行 — 搭配不当（minor）
- 改前：`也就是说，将 \ce{Na+} 推出的电驱动力现在大于将 \ce{Na+} 拉入的化学驱动力，因此 $I_\text{Na}$ 向外移动。`
- 改后：`也就是说，将 \ce{Na+} 推出的电驱动力现在大于将 \ce{Na+} 拉入的化学驱动力，因此 $I_\text{Na}$ 的方向向外。`
- 理由：A current does not "移动" (move); its direction is outward. Keep the symbol and change only the predicate.
- 依据：电流方向 vs 电荷移动；中文电学习惯"电流方向向外" / grammar

## 第 54 行 — 术语翻译错误（major）
- 改前：`什么机制负责调节膜的 \ce{Na+} 和 \ce{K+} 渗透性的变化？`
- 改后：`什么机制负责调节膜的 \ce{Na+} 和 \ce{K+} 通透性的变化？`
- 理由：membrane permeability 的生理学通行译名为“膜通透性”，“渗透性”易与渗透压（osmotic）混淆；本段第 55 行同指该概念。
- 依据：inferred（生理学通行译法，术语表未收 permeability） / terms

## 第 55 行 — 术语统一（major）
- 改前：`\textit{霍奇金}和\textit{安德鲁$\cdot$赫胥黎}推断 \ce{Na+} 和 \ce{K+} 渗透率直接受膜电压调节。`
- 改后：`\textit{霍奇金}和\textit{安德鲁$\cdot$赫胥黎}推断 \ce{Na+} 和 \ce{K+} 通透性直接受膜电压调节。`
- 理由：同段第 54 行译作“渗透性”、此处“渗透率”，同一 permeability 出现两种译名且均非规范；统一为“通透性”。
- 依据：inferred（同段内部一致性 + 通行译法） / terms

## 第 91 行 — 术语统一（minor）
- 改前：`	通过产生与通过膜的离子电流相等且相反的电流，电压钳位回路自动防止离子电流改变膜电位的指令值。`
- 改后：`	通过产生与通过膜的离子电流相等且相反的电流，电压钳回路自动防止离子电流改变膜电位的指令值。`
- 理由：voltage-clamp circuit 应作“电压钳回路”，与第 103 行“电压钳回路”及术语表 Voltage-clamp=电压钳 一致；“钳位”为另译。
- 依据：glossary（preface.tex 7743 Voltage-clamp=电压钳） / terms

## 第 94 行 — 术语统一（minor）
- 改前：`	\quad \quad 电压钳位是一种负反馈系统，这种系统的输出值（在这种情况下为$V_m$）作为输入反馈给系统，并与参考值（命令信号）进行比较。`
- 改后：`	\quad \quad 电压钳是一种负反馈系统，这种系统的输出值（在这种情况下为$V_m$）作为输入反馈给系统，并与参考值（命令信号）进行比较。`
- 理由：同上，“电压钳位”与全书“电压钳”不统一，且第 78 行已用“钳制”；统一词形。
- 依据：glossary（preface.tex 7743） / terms

## 第 96 行 — 术语统一（minor）
- 改前：`	因此，实际的膜电位自动且精确地遵循命令电位。`
- 改后：`	因此，实际的膜电位自动且精确地遵循指令电位。`
- 理由：command potential 在本段第 85、98、124 行均作“指令电位”，仅此处作“命令电位”，应统一。
- 依据：inferred（段内一致性） / terms

## 第 127 行 — 术语统一（major）
- 改前：`	贴片移液管密封在细胞上，移液管下的膜破裂，从而在细胞内部和移液管之间提供电连续性。`
- 改后：`	膜片移液管密封在细胞上，移液管下的膜破裂，从而在细胞内部和移液管之间提供电连续性。`
- 理由：patch pipette 中 patch 指膜片（patch clamp=膜片钳，见术语表），第 107、110 行亦用“膜片”“膜片钳”；“贴片”为误译且与全段不一致。
- 依据：glossary（preface.tex 5210 patch-clamp amplifier=膜片钳放大器） / terms

## 第 147 行 — 术语统一（minor）
- 改前：`典型的电压钳实验从将膜电位钳制在其静止值开始。`
- 改后：`典型的电压钳实验从将膜电位钳制在其静息值开始。`
- 理由：resting value 指静息电位水平，全书 resting 译“静息”（如第 150 行“静息离子通道”）；“静止值”不统一。
- 依据：inferred（段内一致性） / terms

## 第 151 行 — 术语统一（minor）
- 改前：`通过这些通道的电流称为\textit{泄漏电流} $I_l$，这些通道的总电导称为漏电导（$g_l$）。`
- 改后：`通过这些通道的电流称为\textit{泄漏电流} $I_l$，这些通道的总电导称为泄漏电导（$g_l$）。`
- 理由：leakage 在术语表作“泄漏”（leakage current=泄漏电流），第 151 行同句已用“泄漏电流”，此处“漏电导”应统一为“泄漏电导”。
- 依据：glossary（preface.tex 3870 leakage current=泄漏电流） / terms

## 第 159 行 — 术语统一（minor）
- 改前：`		A. 小的去极化（10 毫伏）会引发电容电流 $I_c$ 和漏电流 $I_l$，它们是总膜电流 ($I_m$) 的组成部分。`
- 改后：`		A. 小的去极化（10 毫伏）会引发电容电流 $I_c$ 和泄漏电流 $I_l$，它们是总膜电流 ($I_m$) 的组成部分。`
- 理由：leakage current 术语表定为“泄漏电流”，第 151、172 行亦作“泄漏电流”，此处简作“漏电流”不统一。
- 依据：glossary（preface.tex 3870） / terms

## 第 190 行 — 术语统一（minor）
- 改前：`漏电导$g_l$是常数；`
- 改后：`泄漏电导$g_l$是常数；`
- 理由：与第 151 行统一为“泄漏电导”。
- 依据：glossary（preface.tex 3870） / terms
