# ch00_g073 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 73 段
- 原文件行：6557–6648

## 第 6572 行 — 术语翻译错误（minor）
- 改前：`	Silent synapse  && 静寂突触 \\`
- 改后：`	Silent synapse  && 沉默突触 \\`
- 理由：silent synapse 的通行中文译名为“沉默突触”，本书正文亦一律如此（chap43 第 474 行，chap54 第 193、205、212、226、227 行，含图注“沉默突触解除沉默”）；术语表此条作“静寂突触”与正文不一致，属孤例，应统一为“沉默突触”。
- 依据：chap43.tex:474、chap54.tex:193/205/212/226/227 均作“沉默突触” / grammar

## 第 6581 行 — 术语翻译错误（major）
- 改前：`	sirtuins  && 乙酰化酶 \\`
- 改后：`	sirtuins  && 去乙酰化酶 \\`
- 理由：sirtuins（SIRT 家族）是 NAD+ 依赖的组蛋白去乙酰化酶，催化的是脱乙酰反应；“乙酰化酶”指 acetyltransferase，催化方向相反，属概念译错（疑为漏译“去”字）。本词条在术语表中是规范条目，应先按概念订正；chap64 第 168、169 行正文同样作“乙酰化酶”，需术语 agent 另行全书修订。
- 依据：sirtuins 为去乙酰化酶（术语通行译法）；chap64.tex:168-169 同误需全书同步 / grammar

## 第 6623 行 — 术语翻译错误（major）
- 改前：`	SM protein && \href{https://baike.baidu.com/item/%E8%A1%80%E6%B8%85%E7%B2%98%E8%9B%8B%E7%99%BD/10482199}{血清粘蛋白} \\`
- 改后：`	SM protein && \href{https://baike.baidu.com/item/%E8%A1%80%E6%B8%85%E7%B2%98%E8%9B%8B%E7%99%BD/10482199}{SM蛋白（Sec1/Munc18样蛋白）} \\`
- 理由：英文原书第 391 页定义：Munc18 的同系物称为 SM proteins（sec1/Munc18-like proteins），是 SNARE 介导的细胞内融合所必需；“SM”指 sec1/Munc18，与“血清粘蛋白”（seromucoid）毫无关系，现译系按字面误拆缩写造成的概念错误。chap15 第 851、854、1161 行正文亦作“血清粘蛋白”，需术语 agent 全书同步；本条目的 \href 目标页仍是“血清粘蛋白”词条，改文字后链接需后续替换为目标页。
- 依据：review/pdf/pages/391.txt:8-10 “Homologs of Munc18, referred to as SM proteins (sec1/Munc18-like proteins)” / grammar
