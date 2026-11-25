# ch00_g070 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 70 段
- 原文件行：6282–6372

## 第 6284 行 — 错别字（minor）
- 改前：`	rough endoplasmic reticulum (RER)   && 糙面内质网 \\`
- 改后：`	rough endoplasmic reticulum (RER)   && 粗面内质网 \\`
- 理由：rough endoplasmic reticulum 的通行中文名为“粗面内质网”；本书正文亦一律作“粗面内质网”（如 chap07 第 155、171、188 等行，chap10 第 658 行，chap50 第 127 行），此处“糙面”系“粗面”的形近误写，术语表中与此相反，属孤例。
- 依据：chap07.tex:155/171/188、chap10.tex:658、chap50.tex:127 均作“粗面内质网” / grammar

## 第 6294 行 — 标点误用（minor）
- 改前：`	Rubinstein-Taybi syndrome  && \makecell[l]{阔拇指综合症, \\鲁宾斯坦-泰比综合症} \\`
- 改后：`	Rubinstein-Taybi syndrome  && \makecell[l]{阔拇指综合症，\\鲁宾斯坦-泰比综合症} \\`
- 理由：\makecell 单元格内两个中文译名之间的逗号使用了半角逗号加空格，与中文行文标点体例不符，属中英文标点混用；应改为全角逗号，保留单元格内的换行命令 \\。
- 依据：体例约定“中文行文使用中文标点”；同单元格另一分隔符为 \\ 换行 / grammar

## 第 6342 行 — 错别字（minor）
- 改前：`	Sanger Brown   && 桑各$\cdot$布朗 \\`
- 改后：`	Sanger Brown   && 桑格$\cdot$布朗 \\`
- 理由：英文姓氏 Sanger 的通行音译为“桑格”（如桑格测序）；“桑各”系“格/各”形近误写。注意第 24 章（chap24.tex 第 74 行）同一人名亦写作“桑各”，需另行统一，超出本单元行范围。
- 依据：Sanger 姓氏通行译名“桑格”；同表 6339 行 Sanford→桑福德 的常规音译 / grammar

## 第 6345 行 — 错别字（minor）
- 改前：`	Santiago Ramony Cajal   && 圣地亚哥$\cdot$拉蒙$\cdot$卡哈尔 \\`
- 改后：`	Santiago Ramón y Cajal   && 圣地亚哥$\cdot$拉蒙-卡哈尔 \\`
- 理由：英文词条把西班牙语姓名 “Ramón y Cajal” 误拼为 “Ramony”（漏重音符并把连接词 y 并入姓），英文 PDF 原文作 “Santiago Ramón y Cajal”，应还原。
- 依据：review/pdf/chap01_en_excerpt.txt:118 “Golgi and the Spaniard Santiago Ramón y Cajal”；preface.tex 其他词条已使用 á/é/ó 等重音字符，改后编译无碍 / grammar
