# ch04_pre 审阅改动

- 章：chap04 / 神经回路介导行为的神经解剖学基础
- 小节：（章首导言）
- 原文件行：1–37

## 第 3 行 — 搭配不当（minor）
- 改前：`人脑执行任务的方式是当前任何计算机都无法企及的。`
- 改后：`人脑执行任务的方式，当前任何计算机都无法企及。`
- 理由：Subject '方式' (a manner) cannot be the object of '企及' (to reach/attain a level), so the 主谓/主宾 collocation fails; splitting the predicate into a separate clause restores idiomatic Chinese without changing meaning.
- 依据：汉语搭配习惯：'无法企及'通常与'水平、成就'等搭配，不与'方式'搭配。 / grammar

## 第 5 行 — 搭配不当（minor）
- 改前：`事实上，我们所有的感知能力（包括视、听、嗅、味和触摸）都是分析的胜利。`
- 改后：`事实上，我们所有的知觉能力（包括视觉、听觉、嗅觉、味觉和触觉）都是分析的胜利。`
- 理由：The coordinate items are asymmetric: single-syllable 视/听/嗅/味 are paired with the disyllabic 触摸, and single-syllable forms are abbreviated names, which the style rules discourage. Making all five items disyllabic sensory-modality names fixes the parallelism.
- 依据：style_rules.md 二、体例约定：尽量不用英文缩写/简称，使用中文全称；并列成分形式应一致。 / grammar

## 第 23 行 — 指代不明（minor）
- 改前：`最后，我们提供了大脑回路的预览，这些回路有助于产生我们日常生活的记忆，称为外显记忆（见第~\ref{chap:chap52}~章和第~\ref{chap:chap54}~章）。`
- 改后：`最后，我们提供了大脑回路的预览，这些回路有助于产生我们日常生活的记忆，这类记忆称为外显记忆（见第~\ref{chap:chap52}~章和第~\ref{chap:chap54}~章）。`
- 理由：'称为外显记忆' has no explicit subject; the nearest candidate is '回路', but what is named episodic/explicit memory is the memory, not the circuits. Adding '这类记忆' makes the referent unambiguous.
- 依据：原文语义：被称为外显记忆的是记忆而非回路。 / grammar

## 第 26 行 — 成分残缺（minor）
- 改前：`此外，记忆系统中回路之间通路的组织与运动和感觉系统中的组织不同。`
- 改后：`此外，记忆系统中回路之间通路的组织与运动和感觉系统中通路的组织不同。`
- 理由：The comparison is between '回路之间通路的组织' and a bare '组织'; omitting '通路的' leaves the second term of the comparison incomplete and shifts the compared object from pathway organisation to organisation in general.
- 依据：比较句前后项应指同一对象：'……通路的组织' 对 '……通路的组织'。 / grammar

## 第 27 行 — 成分残缺（minor）
- 改前：`这突显了一个基本的神经生物学原则，即大脑的不同回路已经进化出了最有效执行特定功能的组织结构。`
- 改后：`这突显了一个基本的神经生物学原则，即大脑的不同回路已经进化出了最有效地执行特定功能的组织结构。`
- 理由：'最有效' functions adverbially on the verb '执行', so the adverbial marker '地' is required; without it the phrase reads as an attributive modifying '功能'.
- 依据：状语修饰动词需用'地'：'有效地执行'。 / grammar

## 第 35 行 — 标点误用（minor）
- 改前：`第三，大脑皮层的离散\textit{区域}专门负责感觉、运动、或联合功能（例如记忆）。`
- 改后：`第三，大脑皮层的离散\textit{区域}专门负责感觉、运动或联合功能（例如记忆）。`
- 理由：A 顿号 is used together with the conjunction '或' before the last coordinate item; per Chinese punctuation convention only one of the two should appear, so the redundant 顿号 is deleted.
- 依据：并列成分末项前用连词'或'时不再加顿号。 / grammar

## 第 6 行 — 术语翻译错误（major）
- 改前：`同样，我们所有的自主行为都是工程学的胜利。`
- 改后：`同样，我们所有的随意行为都是工程学的胜利。`
- 理由：English is 'voluntary actions'; 自主 in this book denotes autonomic (自主神经系统, glossary entry 'autonomic nervous system'), so 自主行为 collides with autonomic and misreads voluntary as involuntary. Standard physiology renders voluntary as 随意.
- 依据：glossary: autonomic nervous system=自主神经系统; English excerpt 'all of our voluntary actions' / terms

## 第 7 行 — 术语统一（major）
- 改前：`感知和运动本身虽然奇妙，但与形成记忆或理解社会规范等复杂认知行为相比，就显得相形见绌了。`
- 改后：`感觉和运动本身虽然奇妙，但与形成记忆或理解社会规范等复杂认知行为相比，就显得相形见绌了。`
- 理由：English is 'Sensation and movement'; the book consistently uses 感觉 for sensation (感觉输入/感觉模式/感觉处理), while 感知 corresponds to perception. Using 感知 here also blurs the sensation/perception distinction.
- 依据：English excerpt 'Sensation and movement …'; internal usage at lines 16–17 / terms

## 第 17 行 — 术语统一（minor）
- 改前：`我们特别关注触觉作为一种感觉模式，因为躯体感觉系统被特别透彻地研究过，并且触觉清晰地展示了从脊髓到大脑皮层等多个层面上感觉处理回路的交互作用。`
- 改后：`我们特别关注触觉作为一种感觉模态，因为躯体感觉系统被特别透彻地研究过，并且触觉清晰地展示了从脊髓到大脑皮层等多个层面上感觉处理回路的交互作用。`
- 理由：English is 'touch as a sensory modality'; 模态 is the standard rendering of modality and matches the parallel occurrence at line 20 after t005.
- 依据：English excerpt 'touch as a sensory modality'; internal line 20 / terms

## 第 10 行 — 术语统一（minor）
- 改前：`大脑之所以能完成这些计算壮举，是因为其神经细胞以非常精确的功能回路相互连接。`
- 改后：`大脑之所以能完成这些计算壮举，是因为其神经元以非常精确的功能回路相互连接。`
- 理由：English 'nerve cells' is the informal synonym of neurons; this book otherwise uses 神经元 throughout (lines 25, 32, 34), so unify to 神经元.
- 依据：English excerpt 'its nerve cells are wired together'; internal lines 25/32/34 / terms
