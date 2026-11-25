# ch00_g054 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 54 段
- 原文件行：4824–4914

## 第 4835 行 — 术语翻译错误（major）
- 改前：`	Normetanephrine (NM)  && 去甲肾上腺素 \\`
- 改后：`	Normetanephrine (NM)  && 去甲变肾上腺素 \\`
- 理由：Normetanephrine 是去甲肾上腺素的 O-甲基化代谢产物，与 norepinephrine 并非同一物质；此处译文与本小节第 4829 行 norepinephrine 的译文完全相同，显系照抄上一词条。
- 依据：药理学与临床检验通行译名：metanephrine 译“变肾上腺素”，normetanephrine 译“去甲变肾上腺素”（亦作“去甲氧基肾上腺素”）；同表第 4829 行已有 norepinephrine→去甲肾上腺素，两词条译文不应重复。 / grammar

## 第 4862 行 — 术语翻译错误（minor）
- 改前：`	nucleus raphe magnus   && 大中缝核  \\`
- 改后：`	nucleus raphe magnus   && 中缝大核  \\`
- 理由：“大中缝核”语序不合汉语解剖学名词习惯，raphe magnus nucleus 的通行译名为“中缝大核”，且本书正文一致使用该译名。
- 依据：chap20/chap20.tex 第 604、613、616、722 行与 chap40/chap40.tex 第 921 行均作“中缝大核”；解剖学名词亦作“中缝大核”。 / grammar

## 第 4883 行 — 术语翻译错误（minor）
- 改前：`	N-methyl-4-phenylpyridinium (MPP$^+$)  && N-甲基-4-苯基吡啶  \\`
- 改后：`	N-methyl-4-phenylpyridinium (MPP$^+$)  && N-甲基-4-苯基吡啶鎓  \\`
- 理由：pyridinium 指吡啶鎓（阳离子），原译只作“吡啶”，漏译表示阳离子的“鎓”，与 MPP$^+$ 的化学含义不符。
- 依据：有机化学命名：pyridinium = 吡啶鎓；MPP+ 即 N-甲基-4-苯基吡啶鎓离子。 / grammar

## 第 4914 行 — 术语翻译错误（minor）
- 改前：`	oculomotor vermis (OMV)     && 动眼神经小脑蚓体   \\`
- 改后：`	oculomotor vermis (OMV)     && 动眼小脑蚓部   \\`
- 理由：oculomotor vermis 指与小脑眼动控制相关的蚓部区域，并非动眼神经支配的结构，原译多出“神经”，且“蚓体”不是通行解剖学名词（小脑蚓部）。
- 依据：同表第 4904 行 ocular motor nerve 与第 4911 行 Oculomotor nerve 均译“动眼神经”，与 oculomotor vermis 是不同概念；“小脑蚓部”（cerebellar vermis）为通行译名，“动眼小脑蚓部（OMV）”见小脑眼动研究文献。 / grammar

## 第 4877 行 — 术语翻译错误（minor）
- 改前：`	\makecell[l]{N-arachidonylphosphatidylethanolamine \\ (N-arachidonyl PE)} && N-花生四烯酸磷脂酰乙醇胺  \\`
- 改后：`	\makecell[l]{N-arachidonylphosphatidylethanolamine \\ (N-arachidonyl PE)} && N-花生四烯酰磷脂酰乙醇胺  \\`
- 理由：arachidonyl 是花生四烯酸的酰基形式，应译『花生四烯酰』；本表第 36 行 2-arachidonylglycerol 即译作『2-花生四烯酰甘油』，同表内部已确立该词根。N-arachidonyl PE（NAPE）通行译名为『N-花生四烯酰磷脂酰乙醇胺』；现译『花生四烯酸』把酰基误作酸。chap14 第 351 行同词可另行同步。
- 依据：chap0/preface.tex:36；本行英文 N-arachidonylphosphatidylethanolamine；chap14/chap14.tex:351 / terms

## 第 4880 行 — 术语统一（minor）
- 改前：`	N-ethylmaleimide-sensitive fusion protein (NSF)  && \href{https://baike.baidu.com/item/NSF/15448963}{N-乙基顺丁烯二酰亚胺敏感性的融合蛋白}  \\`
- 改后：`	N-ethylmaleimide-sensitive fusion protein (NSF)  && \href{https://baike.baidu.com/item/NSF/15448963}{N-乙基马来酰亚胺敏感的融合蛋白}  \\`
- 理由：maleimide 在本表 SNAREs 相关条目（6657、7058、7680 行）统一作『马来酰亚胺』，本行却作『顺丁烯二酰亚胺』，同一化学基团两种译名；且『敏感性的融合蛋白』多一『性』，不合通行译名『N-乙基马来酰亚胺敏感的融合蛋白』。chap15 正文沿用『顺丁烯二酰亚胺』，采纳本 patch 后需另行全书同步。
- 依据：chap0/preface.tex:6657,7058,7680；chap15/chap15.tex:706,817,860,861；NEM/NSF 生化文献通行名『马来酰亚胺』 / terms
