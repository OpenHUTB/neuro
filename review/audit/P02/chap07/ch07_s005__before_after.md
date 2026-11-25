# ch07_s005 审阅改动

- 章：chap07 / 神经系统的细胞
- 小节：细胞表面膜和细胞外物质在细胞内循环利用
- 原文件行：740–756

## 第 743 行 — 成分残缺（minor）
- 改前：`这种运输对于维持\textit{细胞质膜}表面的稳定状态至关重要。`
- 改后：`这种运输对于维持\textit{细胞质膜}面积的稳定状态至关重要。`
- 理由：原文为“maintaining the area of the membrane in a steady state”，重心是维持“膜面积”恒定；现译只剩“表面的稳定状态”，脱落了中心语“面积”，句子意思变成维持表面状态，与上一句“平衡囊泡运输”所述膜面积收支的语境脱节。补出“面积”即可，句式不动。
- 依据：style_rules 一.2 成分残缺；英文原文（split_full_doc/13.md）“maintaining the area of the membrane in a steady state” / grammar

## 第 745 行 — 术语翻译错误（minor）
- 改前：`它还将营养物质和分子（例如可消耗的受体配体和受损的膜蛋白）清除到细胞的降解区。`
- 改后：`它还将营养物质和分子（例如可消耗的受体配体和受损的膜蛋白）清除到细胞的降解隔室。`
- 理由：原文“the degradative compartments of the cells”为复数“隔室”，指溶酶体等膜性降解区室，并非笼统的“区”；本小节及本章其余处均以“隔室”对译 compartment（第 155、625 行），此处“降解区”既不合术语，也易被读成细胞内的一个区域。
- 依据：style_rules 一.8；英文原文“degradative compartments”；第 155、625 行“隔室”用例 / grammar

## 第 750 行 — 术语翻译错误（major）
- 改前：`网格蛋白外膜通过跨膜受体选择性地与将被吸收到细胞中的细胞外分子相互作用。`
- 改后：`网格蛋白包被通过跨膜受体选择性地与将被吸收到细胞中的细胞外分子相互作用。`
- 理由：clathrin coat 的 coat 意为“包被/衣被”，非“外膜”（outer membrane 指线粒体等的外膜，为另一结构）。同句 749 行已用“网格蛋白包被的囊泡”，此处应改“包被”以正确且一致。
- 依据：chap0/preface.tex:1317 Coated pit=包被小窝；本小节 749 行“网格蛋白包被的囊泡”；chap15:722“未包被的凹坑”(non-coated pits) / terms

## 第 753 行 — 术语翻译错误（major）
- 改前：`大块的\textit{细胞质膜}也可以通过更大的、无外膜的空泡回收，这些空泡也会与早期核内体融合（大量内吞作用）。`
- 改后：`大块的\textit{细胞质膜}也可以通过更大的、无包被的空泡回收，这些空泡也会与早期核内体融合（大量内吞作用）。`
- 理由：non-coated vacuoles 的 non-coated 指“无包被”，与 coat=包被 的译法一致；“无外膜”将 coat 误作 outer membrane。
- 依据：chap15:722“未包被的凹坑”(non-coated pits)；chap0/preface.tex:1317 Coated pit=包被小窝 / terms

## 第 749 行 — 术语统一（minor）
- 改前：`很大一部分内吞运输在网格蛋白包被的囊泡中进行。`
- 改后：`很大一部分胞吞运输在网格蛋白包被的囊泡中进行。`
- 理由：同一英文术语 endocytic traffic 在本小节出现两种译法：742 行作“胞吞运输”，749 行作“内吞运输”，属同概念异译，应统一为术语表已登记的“胞吞运输”。
- 依据：chap0/preface.tex:2121 endocytic traffic=胞吞运输；本小节 742 行同类表述为“胞吞运输” / terms
