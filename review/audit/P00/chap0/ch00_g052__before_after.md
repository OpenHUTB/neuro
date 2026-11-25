# ch00_g052 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 52 段
- 原文件行：4642–4733

## 第 4650 行 — 术语翻译错误（minor）
- 改前：`	nematode worm   &&  已知线虫 \\`
- 改后：`	nematode worm   &&  线虫 \\`
- 理由：英文词条 nematode worm 即“线虫”，“已知”无对应英文成分，属多译出的字，且“已知线虫”不成词，易被误读为“已知的线虫”。
- 依据：nematode 在正文均译为“线虫”：第 2 章 chap02.tex:672“秀丽隐杆线虫这一线虫物种”、第 63 章 chap63.tex:352、第 29 章 chap29.tex:439 等；同表 Caenorhabditis elegans 亦作“秀丽隐杆线虫”（preface.tex:946）。 / grammar

## 第 4695 行 — 错别字（minor）
- 改前：`	Neurotrophic Factors   && \href{https://baike.baidu.com/item/%E7%A5%9E%E7%BB%8F%E7%B4%A0%E8%90%A5%E5%85%BB%E5%9B%A0%E5%AD%90}{神经素营养因子} \\`
- 改后：`	Neurotrophic Factors   && \href{https://baike.baidu.com/item/%E7%A5%9E%E7%BB%8F%E7%B4%A0%E8%90%A5%E5%85%BB%E5%9B%A0%E5%AD%90}{神经营养因子} \\`
- 理由：“神经素营养因子”为衍字致误，neurotrophic factor 的规范译名是“神经营养因子”；该词条链接的百度百科条目本身即“神经营养因子”。
- 依据：全书正文一致作“神经营养因子”：chap07.tex:1015、chap43.tex:369、chap46.tex:581；同表脑源性/睫状/胶质细胞源性神经营养因子各条（preface.tex:878、1274、2723）亦同。仅改显示文字，\href 参数未动。 / grammar

## 第 4718 行 — 错别字（minor）
- 改前：`	neural crest  && \href{https://baike.baidu.com/item/%E7%A5%9E%E7%BB%8F%E8%84%8A/53458921?fr=ge_ala}{神经脊} \\`
- 改后：`	neural crest  && \href{https://baike.baidu.com/item/%E7%A5%9E%E7%BB%8F%E8%84%8A/53458921?fr=ge_ala}{神经嵴} \\`
- 理由：neural crest 的规范解剖学译名是“神经嵴”，“脊”为形近误字；全书正文绝大多数作“神经嵴”。
- 依据：chap18.tex:54、chap40.tex:328/379/491、chap45.tex:113/128/443/548/839、chap46.tex:354–830 均作“神经嵴”（仅 chap45.tex:365 个别处误作“脊”）。仅改显示文字，\href 参数（URL 仍编码为“神经脊”）按约束未动。 / grammar
