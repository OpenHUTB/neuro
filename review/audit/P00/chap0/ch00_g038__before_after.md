# ch00_g038 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 38 段
- 原文件行：3375–3464

## 第 3442 行 — 术语翻译错误（major）
- 改前：`	interstitial nucleus of Cajal (iC)   && 间位核  \\`
- 改后：`	interstitial nucleus of Cajal (iC)   && 卡哈尔间质核  \\`
- 理由：词条为 interstitial nucleus of Cajal，interstitial 意为“间质”，通行译名为“卡哈尔间质核”；“间位核”是 interposed nucleus 的译名（本表第 3387 行），此处把两个不同的脑内结构混为一谈，且与本表第 3374 行 interstitial nucleus of the anterior hypothalamus 译“下丘脑前间质核”的处理不一致。
- 依据：本表第 3374 行 interstitial 译“间质”；第 3387 行 interposed nucleus 译“间位核”；interstitial nucleus of Cajal 的通行中文名为“卡哈尔间质核” / grammar

## 第 3415 行 — 术语翻译错误（minor）
- 改前：`	internal mouthparts   && \href{https://baike.baidu.com/item/%E6%8D%95%E5%90%B8%E5%BC%8F%E5%8F%A3%E5%99%A8/6468218}{口腔内部器官}  \\`
- 改后：`	internal mouthparts   && \href{https://baike.baidu.com/item/%E6%8D%95%E5%90%B8%E5%BC%8F%E5%8F%A3%E5%99%A8/6468218}{内口器}  \\`
- 理由：词条为 internal mouthparts，mouthparts 即“口器”（紧邻的第 3413 行注释亦注明“口器（Mouthparts）”），指昆虫头部的取食附肢，并非口腔内的器官；译作“口腔内部器官”把 mouthparts 误作 organ，且与本行链接所指向的百度百科“捕吸式口器”词条不符。
- 依据：第 3413 行注释：口器（Mouthparts）也称取食器……；本行链接目标为百度百科“捕吸式口器”；mouthparts 的通行译名为“口器” / grammar

## 第 3452 行 — 错别字（minor）
- 改前：`	inverse dynamic   && \href{https://baike.baidu.com/item/%E5%8F%8D%E5%90%91%E5%8A%A8%E5%8A%9B%E5%AD%A6}{反向动力学}  \\`
- 改后：`	inverse dynamics   && \href{https://baike.baidu.com/item/%E5%8F%8D%E5%90%91%E5%8A%A8%E5%8A%9B%E5%AD%A6}{反向动力学}  \\`
- 理由：英文词条漏词尾 s：运动控制领域的标准术语为 inverse dynamics（反向动力学），与本行中文译名“反向动力学”及第 37 章正文用法对应。
- 依据：标准术语为 inverse dynamics；本行中文译名“反向动力学”；chap37.tex 第 533 行“准确的手臂反向动力学模型” / grammar

## 第 3377 行 — 术语统一（major）
- 改前：`	internal globus pallidus (GPi, Gpi)  && 内侧苍白球核  \\`
- 改后：`	internal globus pallidus (GPi, Gpi)  && 内侧苍白球  \\`
- 理由：同一结构（internal globus pallidus / GPi）在本表出现两个译名：3377 作「内侧苍白球核」，3384 作「内侧苍白球」；GPe 已作「外侧苍白球」（2267）。取「内侧苍白球」，与「外侧苍白球」及 segment 的「内侧部/外侧部」译法平行；P00/chap0/ch00_g025 已登记同一规范译名。
- 依据：preface.tex:2267 外侧苍白球；3384 内侧苍白球；review/units/P00/chap0/ch00_g025__terms.json 冲突条（proposed_canonical=内侧苍白球） / terms

## 第 3424 行 — 术语统一（minor）
- 改前：`	intralaminar nuclei  && \href{https://baike.baidu.com/item/%E9%AB%93%E6%9D%BF%E5%86%85%E6%A0%B8%E5%9B%A2/22991474}{髓板内核团}  \\`
- 改后：`	intralaminar nuclei  && \href{https://baike.baidu.com/item/%E9%AB%93%E6%9D%BF%E5%86%85%E6%A0%B8%E5%9B%A2/22991474}{髓板内核}  \\`
- 理由：intralaminar nuclei（3424）与 intralaminar thalamic nuclei（3427）指同一组丘脑核，本表分别作「髓板内核团」「丘脑髓板内核」，后缀不一；正文（P01 chap04）已按「髓板内核」统一，此处取「髓板内核」对齐全书。
- 依据：preface.tex:3427 丘脑髓板内核；review/reports/P01_conflicts.md（正文统一为「髓板内核」） / terms
