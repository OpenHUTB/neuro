# ch09_s002_ss003 审阅改动

- 章：chap09 / 膜电位和神经元的被动电特性
- 小节：ce{Na+}、ce{K+}和~ce{Ca^2+}的电化学梯度由离子的主动传输建立
- 原文件行：276–359

## 第 288 行 — 指代不明（minor）
- 改前：`正如我们在上一章中看到的，泵类似于离子通道，因为它们催化离子穿过细胞膜的运动。`
- 改后：`正如我们在上一章中看到的，泵类似于离子通道，因为两者都催化离子穿过细胞膜的运动。`
- 理由：The pronoun "它们" follows "离子通道" and so reads as referring only to channels, whereas the comparison requires the shared property of pumps and channels; "两者都" makes the reference explicit.
- 依据：style_rules §一.6 (指代不明); semantics of the comparison clause. / grammar

## 第 290 行 — 搭配不当（minor）
- 改前：`首先，虽然离子通道是允许离子沿其电化学梯度向下移动的被动管道，但泵需要化学能源来逆着其电化学梯度传输离子。`
- 改后：`首先，虽然离子通道是允许离子沿其电化学梯度向下移动的被动管道，但泵需要化学能来逆着其电化学梯度转运离子。`
- 理由："化学能源" denotes an energy resource (e.g. fuels); the sense here is chemical energy as a driving source, i.e. "化学能".
- 依据：style_rules §一.3 (搭配不当); standard usage of 化学能 for chemical energy. / grammar

## 第 301 行 — 搭配不当（minor）
- 改前：`在神经元活动剧烈期间，\ce{Na+} 内流增加导致 \ce{Na+}-\ce{K+} 泵活动增加，从而产生延长的外向电流，导致持续几分钟的超极化后电位，直到恢复正常的 \ce{Na+} 浓度。`
- 改后：`在神经元活动剧烈期间，\ce{Na+} 内流增加导致 \ce{Na+}-\ce{K+} 泵活动增加，从而产生持续时间较长的外向电流，导致持续几分钟的超极化后电位，直到恢复正常的 \ce{Na+} 浓度。`
- 理由："延长" modifies duration, not an electric current; "延长的外向电流" is not idiomatic, while the source sense is a current that lasts longer.
- 依据：style_rules §一.3 (修饰语与中心语搭配); source sense of "prolonged outward current". / grammar

## 第 308 行 — 指代不明（minor）
- 改前：`该浓度比外部浓度低 4 个数量级以上，在哺乳动物中约为 2 毫摩尔。`
- 改后：`该浓度比外部浓度低 4 个数量级以上，后者在哺乳动物中约为 2 毫摩尔。`
- 理由：The 2 mM value describes the external concentration, but the trailing clause attaches to the sentence subject "该浓度" (cytosolic), producing a wrong reading; "后者" pins it to "外部浓度".
- 依据：style_rules §一.6 (指代不明); 50–100 nM intracellular vs ~2 mM extracellular. / grammar

## 第 310 行 — 语序不当（minor）
- 改前：`其他位于内膜的~\ce{Ca^2+}泵，例如光滑的内质网，将~\ce{Ca^2+}从细胞质转运到这些细胞内~\ce{Ca^2+}库中。`
- 改后：`其他位于内膜（例如滑面内质网）的~\ce{Ca^2+}泵将~\ce{Ca^2+}从细胞质转运到这些细胞内~\ce{Ca^2+}库中。`
- 理由：The example "光滑的内质网" illustrates a kind of internal membrane, not a kind of pump; in the current order "泵，例如……内质网" the pump is misidentified with the organelle. Moving the example inside parentheses after "内膜" restores the intended modification.
- 依据：style_rules §一.4 (修饰语位置) and §二 (双破折号内容改用括号). / grammar

## 第 311 行 — 句式杂糅（minor）
- 改前：`钙泵被认为为每个水解的\textit{三磷酸腺苷}分子输送 2 个\ce{Ca^2+}， 2 个质子沿相反方向输送。`
- 改后：`据认为，钙泵每水解 1 个\textit{三磷酸腺苷}分子就输送 2 个\ce{Ca^2+}，同时沿相反方向输送 2 个质子。`
- 理由："被认为为" stacks two 为 and is ungrammatical; the second clause "2 个质子沿相反方向输送" hangs without a connective or predicate link to the main clause, so the two patterns are fused. Rewriting gives one clean passive-report frame plus a parallel second predicate.
- 依据：style_rules §一.5 (句式杂糅) and §一.2 (成分残缺); source sense "is thought to transport ... with 2 protons transported in the opposite direction". / grammar

## 第 336 行 — 搭配不当（minor）
- 改前：`一组不同的突变会导致明显的神经系统疾病、儿童交替性偏瘫、影响身体一侧的瘫痪并在 2 岁以下的儿童中发生。`
- 改后：`一组不同的突变会导致一种明显的神经系统疾病（儿童交替性偏瘫），该病会造成影响身体一侧的瘫痪，并在 2 岁以下的儿童中发生。`
- 理由："儿童交替性偏瘫" is the name of the disease just mentioned, but the 顿号 makes it a second object of "导致", and "影响身体一侧的瘫痪" a third, so the verb governs items that are not coordinate. Parenthetical apposition plus a separate predicate restores the logical structure.
- 依据：style_rules §一.3 (动宾搭配) and §二 (插入说明用括号). / grammar

## 第 345 行 — 搭配不当（minor）
- 改前：`一组不同的突变会导致明显的神经系统疾病、儿童交替性偏瘫、影响身体一侧的瘫痪并在 2 岁以下的儿童中发生。`
- 改后：`一组不同的突变会导致一种明显的神经系统疾病（儿童交替性偏瘫），该病会造成影响身体一侧的瘫痪，并在 2 岁以下的儿童中发生。`
- 理由：Same sentence as line 336 (the paragraph is duplicated verbatim in the source file), so the same coordinate-object problem applies and is fixed identically.
- 依据：style_rules §一.3; duplication of the paragraph at lines 339–345 noted in notes. / grammar

## 第 354 行 — 句式杂糅（minor）
- 改前：`由于~\ce{Na+} 和~\ce{Ca^2+} 的运输方向相反，因此交换器被称为反向转运体。`
- 改后：`由于~\ce{Na+} 和~\ce{Ca^2+} 的转运方向相反，交换器被称为逆向转运蛋白。`
- 理由："由于……因此……" pairs a causal preposition with a causal conjunction, an redundant mixed construction; either marker alone suffices.
- 依据：style_rules §一.5 (句式杂糅). / grammar

## 第 276 行 — 术语统一（major）
- 改前：`\subsection{\ce{Na+}、\ce{K+}和~\ce{Ca^2+}的电化学梯度由离子的主动传输建立}`
- 改后：`\subsection{\ce{Na+}、\ce{K+}和~\ce{Ca^2+}的电化学梯度由离子的主动运输建立}`
- 理由：小节标题对应英文 Active Transport of the Ions。术语表把 active transport 定为“主动运输”，且紧邻的下一小节标题（360 行“Cl- 也被主动运输”）与本章小结（1024、1025、1036 行）均作“主动运输”；本行“主动传输”为孤例，与同章标题体例不一致。
- 依据：preface.tex:169 active transport→主动运输；preface.tex:5707/6390；chap09:360、1024、1025、1036 / terms

## 第 285 行 — 术语统一（minor）
- 改前：`因此，在静息膜电位下，细胞不处于平衡状态，而是处于稳定状态：\ce{Na+} 通过静息通道持续被动流入，\ce{K+} 通过静息通道流出，这恰好被 \ce{Na+}-\ce{K+} 泵抵消。`
- 改后：`因此，在静息膜电位下，细胞不处于平衡状态，而是处于稳态：\ce{Na+} 通过静息通道持续被动流入，\ce{K+} 通过静息通道流出，这恰好被 \ce{Na+}-\ce{K+} 泵抵消。`
- 理由：steady state 在本章统一作“稳态”（246、684、785 行“稳态条件/稳态值”），全书“稳态”6 次、“稳定状态”2 次；本句以“平衡状态”对“稳态”正是标准对照，宜统一术语。
- 依据：chap09:246、684、739、785；全书用词统计 稳态 6 : 稳定状态 2 / terms

## 第 291 行 — 术语统一（minor）
- 改前：`其次，离子在通道中的传输速度要快得多：`
- 改后：`其次，离子在通道中的转运速度要快得多：`
- 理由：同 g003：此处指离子经通道的 transport 速率，属跨膜转运，应与本节“转运”统一，避免同一段内“传输/转运”并用。
- 依据：chap09:310、356、1025；本章“传输”专指信号传递 / terms

## 第 323 行 — 术语统一（minor）
- 改前：`		\ce{Na+}-\ce{Ca^2+}交换器包含 9 个跨膜片段、 2 个对离子传输很重要的重入膜环和 1 个大的细胞质调节环。`
- 改后：`		\ce{Na+}-\ce{Ca^2+}交换器包含 9 个跨膜片段、 2 个对离子转运很重要的重入膜环和 1 个大的细胞质调节环。`
- 理由：图注此处指离子跨膜 transport（重入膜环对离子通过很重要），与 g003/g004 同属“转运”范畴，宜与正文统一；仅改 \caption 文字，未触及 \ce、\ref 与环境结构。
- 依据：chap09:310、356、1025；“传输”在本书用于信号 / terms

## 第 331 行 — 术语统一（minor）
- 改前：`如图~\ref{fig:9_5}A~所示，它们由 110 k 道尔顿 $\alpha$-亚基形成，其大跨膜结构域包含 10 个跨膜 $\alpha$-螺旋。`
- 改后：`如图~\ref{fig:9_5}A~所示，它们由 110 千道尔顿 $\alpha$-亚基形成，其大跨膜结构域包含 10 个跨膜 $\alpha$-螺旋。`
- 理由：kDa 即 kilodalton，中文应作“千道尔顿”；“k 道尔顿”把词头 k 与单位拆开书写，不符合计量单位书写规范（相当于把 kDa 写成 k Da）。
- 依据：kDa 的定义；README 数字与单位体例 / terms

## 第 340 行 — 术语统一（minor）
- 改前：`如图~\ref{fig:9_5}A~所示，它们由 110 k 道尔顿 $\alpha$-亚基形成，其大跨膜结构域包含 10 个跨膜 $\alpha$-螺旋。`
- 改后：`如图~\ref{fig:9_5}A~所示，它们由 110 千道尔顿 $\alpha$-亚基形成，其大跨膜结构域包含 10 个跨膜 $\alpha$-螺旋。`
- 理由：与 331 行为重复段落中的同一表述，须与 g007 同步修改，保持两段一致（该段落重复问题本身见 notes，不属术语范畴）。
- 依据：同 g007；331 行同句 / terms

## 第 350 行 — 术语统一（minor）
- 改前：`这种膜蛋白不是\textit{三磷酸腺苷酶}，而是另一种称为协同转运体的分子。`
- 改后：`这种膜蛋白不是\textit{三磷酸腺苷酶}，而是另一种称为协同转运蛋白的分子。`
- 理由：cotransporter 在本节 324、356 行以及第 8 章 757–759 行均作“协同转运蛋白”，全书“协同转运蛋白”19 次、“协同转运体”3 次；本行为少数变体，应统一。
- 依据：chap09:324、356；chap08:757、758、759；全书用词统计 19:3 / terms

## 第 351 行 — 术语统一（minor）
- 改前：`协同转运体利用存储在第二种离子电化学梯度中的能量，逆着电化学梯度移动一种离子（第~\ref{chap:chap8}~章讨论的\textit{夏科雷登氏结晶} \ce{Cl-}-\ce{H+} 协同转运体是一种交换器）。`
- 改后：`协同转运蛋白利用存储在第二种离子电化学梯度中的能量，逆着电化学梯度移动一种离子（第~\ref{chap:chap8}~章讨论的\textit{夏科雷登氏结晶} \ce{Cl-}-\ce{H+} 协同转运蛋白是一种交换器）。`
- 理由：同 g009：本行前后两处“协同转运体”指同一类蛋白（先定义、后举例 Cl--H+ 交换器），第 8 章同概念均作“协同转运蛋白”；整行内两处一并统一，避免同一行出现两种译名。保留 \ce、\textit、\ref 与花括号不变。
- 依据：chap08:757–759；chap09:324、356；全书 19:3 / terms

## 第 356 行 — 术语统一（major）
- 改前：`因此，由协同转运蛋白驱动的离子通量通常被称为次级主动转运，以区别于由\textit{三磷酸腺苷酶}直接驱动的初级主动转运。`
- 改后：`因此，由协同转运蛋白驱动的离子通量通常被称为次级主动运输，以区别于由\textit{三磷酸腺苷酶}直接驱动的初级主动运输。`
- 理由：术语表 Secondary active transport→“次级主动运输”，本章小结 1025、1036 行（含斜体术语标记）同；“次级主动转运”仅见本行，属体例回退。
- 依据：preface.tex:6390；chap09:1025、1036 / terms
