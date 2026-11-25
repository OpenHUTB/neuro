# ch00_g082 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 82 段
- 原文件行：7379–7470

## 第 7407 行 — 术语翻译错误（minor）
- 改前：`	trisynaptic pathway   && \href{https://baike.baidu.com/item/%E4%B8%89%E7%AA%81%E8%A7%A6%E5%9B%9E%E8%B7%AF/22373705}{三突触通路}  \\`
- 改后：`	trisynaptic pathway   && \href{https://baike.baidu.com/item/%E4%B8%89%E7%AA%81%E8%A7%A6%E5%9B%9E%E8%B7%AF/22373705}{三突触回路}  \\`
- 理由：trisynaptic pathway 指海马经典的“三突触回路”。本行 \href 链接指向的百度百科词条及上方第 7402 行注释均为“三突触回路”，显示文字却作“三突触通路”，与词条及通行译名不一致；\href 参数保持不动，仅改单元格显示文字。
- 依据：百度百科“三突触回路”词条（本行链接目标）；本表 7402 行注释“三突触回路”；CHANGELOG“电路→回路”取向 / grammar

## 第 7420 行 — 术语翻译错误（minor）
- 改前：`	true negative (TN) && 真负  \\`
- 改后：`	true negative (TN) && 真阴性  \\`
- 理由：true negative 在混淆矩阵/信号检测语境通行为“真阴性”（与同表真阳性率、假阳性率构成一组）；“真负”为生硬直译，且 chap17 第 286 行已用“真阴性”。仅改本词条，全书统一由术语 agent 处理。
- 依据：机器学习/信号检测通行译法 true negative=真阴性；同表第 7427 行 true-positive rate=真阳性率；chap17 第 286 行“真阴性” / grammar

## 第 7424 行 — 术语翻译错误（major）
- 改前：`	True positive (TP) && 真正  \\`
- 改后：`	True positive (TP) && 真阳性  \\`
- 理由：True positive (TP) 是混淆矩阵/信号检测术语，通行译法为“真阳性”；现译“真正”在汉语中是副词/形容词（genuine），与英文术语完全不对应，且与同表 true-positive rate“真阳性率”脱节。
- 依据：通行译法 true positive=真阳性；同表第 7427 行真阳性率；chap17 第 243 行“真阳性（命中）” / grammar

## 第 7461 行 — 术语翻译错误（minor）
- 改前：`	twitch force  && 拉扯力  \\`
- 改后：`	twitch force  && 单收缩力  \\`
- 理由：肌肉生理学中 twitch 指单次刺激引起的“单收缩”，twitch force 指单收缩产生的力；“拉扯力”是 pull force 的逐词直译，在本章运动单位语境下不成立。chap31 图注第 237–238 行同译“拉扯力”，需术语 agent 全书一并统一。
- 依据：生理学通行译法 twitch=单收缩/抽动，twitch force=单收缩力 / grammar

## 第 7467 行 — 语序不当（minor）
- 改前：`	\makecell[l]{type 5 metabotropic glutamate \\receptor (mGluR5)}  && 代谢5型谷氨酸受体  \\`
- 改后：`	\makecell[l]{type 5 metabotropic glutamate \\receptor (mGluR5)}  && 代谢型谷氨酸受体5  \\`
- 理由：英文为 type 5 metabotropic glutamate receptor，数字 5 修饰受体亚型而非“代谢型”；现译“代谢5型”读作“代谢的 5 型”，改变了术语结构。同表第 4343 行 metabotropic glutamate receptor 已译“代谢型谷氨酸受体”，mGluR5 通行译名为“代谢型谷氨酸受体5”。chap62 第 308、310 行正文同作“代谢5型谷氨酸受体”，需术语 agent 全书统一。
- 依据：mGluR5 通行中文名“代谢型谷氨酸受体5”；同表 4343 行“代谢型谷氨酸受体” / grammar
