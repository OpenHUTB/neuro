# ch00_g062 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 62 段
- 原文件行：5553–5644

## 第 5555 行 — 术语翻译错误（minor）
- 改前：`	prognosis   && 预断   \\`
- 改后：`	prognosis   && 预后   \\`
- 理由：prognosis 的医学规范译名是“预后”，“预断”不是通行医学译名；本书正文 chap06:676 即作“临床医生对患者的预后判断”，术语表应与之统一。
- 依据：chap06.tex:676；医学通行译名 / terms

## 第 5561 行 — 术语统一（minor）
- 改前：`	prostigmine   && 普洛斯的明   \\`
- 改后：`	prostigmine   && 新斯的明   \\`
- 理由：prostigmine/Prostigmin 与 neostigmine 为同一药物，术语表第 5778 行同一词条作“新斯的明”，chap57:601 正文亦作“新斯的明”；“普洛斯的明”仅为旧商品名音译，造成同一药物两种译名。建议以药典通用名“新斯的明”为唯一规范名，chap15:301 正文的“普洛斯的明”宜同步改。
- 依据：preface.tex:5778（Prostigmin→新斯的明）；chap57.tex:601；chap15.tex:301 待同步 / terms

## 第 5641 行 — 术语翻译错误（minor）
- 改前：`	posterior superior temporal gyri     && 	上颞回后部   \\`
- 改后：`	posterior superior temporal gyri     && 	颞上回后部   \\`
- 理由：superior temporal gyrus 的规范译名为“颞上回”，本表第 6760 行同一术语即作“颞上回”；“上颞回”词序不合解剖学命名，chap55 正文多处使用“颞上回后部”。posterior superior temporal gyri 应译“颞上回后部”。
- 依据：preface.tex:6760；chap55.tex:418/432/439/440 / terms

## 第 5597 行 — 术语统一（minor）
- 改前：`	pontine flexure     && 桥曲   \\`
- 改后：`	pontine flexure     && 脑桥曲   \\`
- 理由：pontine flexure 的规范解剖学名为“脑桥曲”；本书 pontine 系列均译“脑桥”（5600 脑桥排尿中枢、5629 脑桥核），chap45:274 图注亦作“头曲、脑桥曲和颈曲”，仅 chap45:281 与本行作“桥曲”，属同一术语两种译名。
- 依据：preface.tex:5600/5629；chap45.tex:274（及 281 待同步） / terms

## 第 5570 行 — 术语翻译错误（minor）
- 改前：`	\makecell[l]{PTEN-induced putative \\kinase 1 (PINK1)}     && \makecell[l]{蛋白酪氨酸磷酸酶基因\\诱导假定激酶1}   \\`
- 改后：`	\makecell[l]{PTEN-induced putative \\kinase 1 (PINK1)}     && \makecell[l]{磷酸酶及张力蛋白同源物\\诱导假定激酶1}   \\`
- 理由：PTEN 全称为 phosphatase and tensin homolog，规范译名“磷酸酶及张力蛋白同源物”，“蛋白酪氨酸磷酸酶基因”属误译（见本批 g060 单元对 5407 行的修订）。PINK1 名称中 PTEN 部分须随之采用同一译名，故改“PTEN诱导”部分，保留 \makecell 内原有 \\ 换行与“诱导假定激酶1”。注意 chap63 正文多处仍作旧译，采纳本 patch 后需全书同步。
- 依据：preface.tex:5407 英文全称；g060 对 PTEN 的修订决定；chap63 正文待同步 / terms

## 第 5623 行 — 术语统一（minor）
- 改前：`	postsynaptic density 95 (PSD-95)     && 突触后密度蛋白95   \\`
- 改后：`	postsynaptic density 95 (PSD-95)     && 突触后致密物95   \\`
- 理由：postsynaptic density 在本表第 5620 行译“突触后致密物”，本行却译“突触后密度蛋白95”，同一英文术语两种译法；chap13 正文亦多处作“突触后致密物-95”。统一为“突触后致密物95”。
- 依据：preface.tex:5620；chap13.tex:321/323/333-341 / terms
