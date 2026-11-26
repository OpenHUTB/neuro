# ch16_all 审阅改动

- 章：chap16 / 神经递质
- 小节：神经递质
- 原文件行：1–970

## 第 18 行 — 术语翻译错误（minor）
- 改前：`1897 年，3 家实验室独立鉴定了该成分，而对优先权的争夺也解释了为何该递质在默克指数中有 38 个不同的名称，包括肾上腺素（因为它是从肾上腺获得的）。`
- 改后：`1897 年，3 家实验室独立鉴定了该成分，而对优先权的争夺也解释了为何该递质在默克索引中有 38 个不同的名称，包括肾上腺素（因为它是从肾上腺获得的）。`
- 理由：The Merck Index is a reference work whose standard Chinese name is 默克索引; 指数 denotes a numerical index and misrepresents the book title.
- 依据：Context: the transmitter has 38 different names in this reference work; standard Chinese title of 'The Merck Index' is 默克索引. / grammar

## 第 173 行 — 错别字（major）
- 改前：`	\\ & \text{l-巴胺}`
- 改后：`	\\ & \text{l-多巴}`
- 理由：Product label of the tyrosine hydroxylation reaction is L-DOPA (l-多巴); 巴胺 drops the character 多 and is not a valid term.
- 依据：Line 169 and line 186 identify the product as \textit{l-多巴}; reaction converts 酪氨酸 to L-DOPA. / grammar

## 第 238 行 — 错别字（major）
- 改前：`因此，释放去甲肾上腺素的神经元不表达甲基转移酶，释放多巴胺的神经元不表达甲基甲基转移酶或多巴胺 $\beta$-羟化酶。`
- 改后：`因此，释放去甲肾上腺素的神经元不表达甲基转移酶，释放多巴胺的神经元不表达甲基转移酶或多巴胺 $\beta$-羟化酶。`
- 理由：Duplicated 甲基; the enzyme is phenylethanolamine N-methyltransferase (甲基转移酶), as named in line 220.
- 依据：Line 220 uses 苯乙醇胺-N-甲基转移酶; earlier clause on same line uses 甲基转移酶. / grammar

## 第 297 行 — 术语翻译错误（major）
- 改前：`5-羟色胺（5\textit{-羟基色氨酸}）及其衍生的必需氨基酸色氨酸属于一组称为吲哚的芳香族化合物，具有 1 个含氮的五元环与 1 个苯环相连。`
- 改后：`5-羟色胺（5\textit{-羟基色胺}）及其衍生的必需氨基酸色氨酸属于一组称为吲哚的芳香族化合物，具有 1 个含氮的五元环与 1 个苯环相连。`
- 理由：Serotonin is 5-hydroxytryptamine (5-羟基色胺), not 5-hydroxytryptophan (5-羟基色氨酸/5-HTP), which is its precursor; the parenthetical gives the wrong compound.
- 依据：Line 297 defines 5-羟色胺; line 298 correctly uses 5-羟基色氨酸 only for the decarboxylase acting on 5-HTP. / grammar

## 第 411 行 — 术语翻译错误（major）
- 改前：`		在胶质细胞中，\textit{$\gamma$-氨基丁酸}首先通过\textit{谷氨酸脱羧酶}转化为\textit{谷氨酸}。`
- 改后：`		在胶质细胞中，\textit{$\gamma$-氨基丁酸}首先通过\textit{氨基丁酸转氨酶}转化为\textit{谷氨酸}。`
- 理由：In glia GABA is converted to glutamate by GABA transaminase (氨基丁酸转氨酶); glutamate decarboxylase catalyses the opposite reaction (glutamate to GABA), as stated on line 414.
- 依据：Glutamate-GABA cycle: line 414 has glutamate decarboxylase making GABA in nerve terminals; the glial direction needs GABA transaminase. / grammar

## 第 488 行 — 成分残缺（minor）
- 改前：`	如图~\ref{fig:16_3}B~所示，检测合成蛋白的另一种方法涉及与绿色荧光蛋白变体融合的蛋白病毒或转基因表达。`
- 改后：`	如图~\ref{fig:16_3}B~所示，检测合成蛋白的另一种方法涉及与绿色荧光蛋白变体融合的蛋白质的病毒或转基因表达。`
- 理由：Missing structural particle: the intended meaning is viral or transgenic expression of proteins fused to GFP variants, not a 'protein virus'.
- 依据：English original reads 'viral or transgenic expression of proteins fused to green fluorescent protein variants'; '融合的蛋白病毒' is ungrammatical. / grammar

## 第 498 行 — 标点误用（minor）
- 改前：`	\quad \quad 如图~\ref{fig:16_3}~所示，这些市售的二抗用荧光染料标记，并在荧光显微镜下用于在单个神经元细胞体，轴突和突触前释放位点的区域中定位抗原。`
- 改后：`	\quad \quad 如图~\ref{fig:16_3}~所示，这些市售的二抗用荧光染料标记，并在荧光显微镜下用于在单个神经元细胞体、轴突和突触前释放位点的区域中定位抗原。`
- 理由：Coordinate nouns within a sentence require the enumeration comma (顿号), not a full comma, consistent with other enumerations in the chapter.
- 依据：Line 165 and line 664 use 顿号 for noun lists; this list uses 逗号 between 细胞体 and 轴突. / grammar

## 第 929 行 — 术语翻译错误（minor）
- 改前：`3. 周围的突触小泡高度集中在神经末梢，而在大脑中，往往在突触前部位沿轴突静脉曲张。`
- 改后：`3. 周围的突触小泡高度集中在神经末梢，而在大脑中，往往在突触前部位沿轴突膨体。`
- 理由：Axonal varicosities are 轴突膨体/曲张; 静脉曲张 specifically means varicose veins and cannot describe neurites.
- 依据：Context: presynaptic sites along axonal varicosities; neurons have no veins. / grammar

## 第 960 行 — 成分残缺（minor）
- 改前：`10. 了解化学传递分子策略的第一步通常涉及识别突触小泡的内容。`
- 改后：`10. 了解化学传递的分子策略的第一步通常涉及识别突触小泡的内容。`
- 理由：Missing 的 between the modifier 化学传递 and the head 分子策略; the intended phrase is 'molecular strategies of chemical transmission'.
- 依据：English original: 'The first step in understanding the molecular strategies of chemical transmission...'. / grammar
