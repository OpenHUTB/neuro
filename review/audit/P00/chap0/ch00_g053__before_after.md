# ch00_g053 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 53 段
- 原文件行：4734–4823

## 第 4760 行 — 术语翻译错误（critical）
- 改前：`	neuropil  && 神经胶质细胞 \\`
- 改后：`	neuropil  && 神经毡 \\`
- 理由：neuropil 指轴突、树突和胶质突起交织成的致密网络（神经毡），与“神经胶质细胞”（glial cell）是完全不同的概念，此处系明显误译。
- 依据：神经生物学标准译名；本书 chap47 将 neuropilin 译作“神经毡蛋白”，用字与此一致 / terms

## 第 4763 行 — 术语翻译错误（major）
- 改前：`	neuropilins  && \href{https://baike.baidu.com/item/Neuropilins/2251207}{神经轴突指导分子} \\`
- 改后：`	neuropilins  && \href{https://baike.baidu.com/item/Neuropilins/2251207}{神经毡蛋白} \\`
- 理由：neuropilins 是受体蛋白家族的名称，原译“神经轴突指导分子”是描述性短语（相当于 axon guidance molecule），不是蛋白名；正文第 47 章已将 neuropilin 译作“神经毡蛋白”，术语表应与此一致。
- 依据：chap47.tex 第 567 行“丛蛋白和神经毡蛋白受体”；同表第 5497 行 Plexin 译“丛蛋白”，可对照 / grammar

## 第 4736 行 — 术语统一（minor）
- 改前：`	Neurofilament light subunit   && 神经纤丝轻链亚基 \\`
- 改后：`	Neurofilament light subunit   && 神经丝轻链亚基 \\`
- 理由：同一英文 neurofilament 在术语表第 4677 行译为“神经丝”（神经丝重多肽），chap07、chap18 全书亦作“神经丝”，本行“神经纤丝”为孤例。
- 依据：chap0:4677「neurofilament heavy polypeptide (NFH) && 神经丝重多肽」及 chap07 全章用法 / terms

## 第 4769 行 — 术语翻译错误（minor）
- 改前：`	\makecell[l]{nicotinamide mononucleotide \\ adenyltransferase 1 (NMNAT1)}  && \makecell[l]{烟酰胺单核苷酸\\腺嘌呤转移酶1} \\`
- 改后：`	\makecell[l]{nicotinamide mononucleotide \\ adenyltransferase 1 (NMNAT1)}  && \makecell[l]{烟酰胺单核苷酸\\腺苷酰转移酶1} \\`
- 理由：adenyltransferase 转移的是腺苷酰基（adenylyl，即 AMP 基团），规范汉语酶名为“腺苷酰转移酶”；“腺嘌呤转移酶”易与腺嘌呤碱基转移混淆。
- 依据：该酶 EC 2.7.7.1 规范名 nicotinamide-nucleotide adenylyltransferase；chap50 同名酶多处同译，建议后续全书统一 / terms
