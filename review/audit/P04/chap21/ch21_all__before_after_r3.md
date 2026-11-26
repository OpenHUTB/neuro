# ch21_all 审阅改动

- 章：chap21 / 视觉处理的构建本质
- 小节：视觉处理的构建本质
- 原文件行：1–802

## 第 48 行 — 语序不当（major）
- 改前：`现代观点认为知觉是一种积极的创造性过程，不仅仅涉及提供给视网膜的信息，其根源在于\textit{伊曼努尔$\cdot$康德}的哲学，并在20世纪初由德国心理学家\textit{马克斯$\cdot$韦特海默}，\textit{库尔特$\cdot$考夫卡}详细发展和\textit{沃尔夫冈$\cdot$苛勒}（他创立了格式塔心理学学院）。`
- 改后：`现代观点认为知觉是一种积极的创造性过程，不仅仅涉及提供给视网膜的信息，其根源在于\textit{伊曼努尔$\cdot$康德}的哲学，并在20世纪初由德国心理学家\textit{马克斯$\cdot$韦特海默}、\textit{库尔特$\cdot$考夫卡}和\textit{沃尔夫冈$\cdot$苛勒}（他创立了格式塔心理学学院）详细发展。`
- 理由：The predicate 详细发展 is misplaced before the third name, so the three Gestalt psychologists are not coordinated as a single object of 由...详细发展; the comma between two names should be an enumeration comma.
- 依据：English source: developed in detail by Max Wertheimer, Kurt Koffka, and Wolfgang Köhler; line 89 uses the same three-name coordination pattern. / grammar

## 第 88 行 — 术语翻译错误（minor）
- 改前：`分离视觉场景中的人物和背景是物体识别的重要步骤。`
- 改后：`分离视觉场景中的图形和背景是物体识别的重要步骤。`
- 理由：人物 means people, but the concept is figure-ground segregation; this is a mistranslation of figure.
- 依据：Line 89 uses 可识别的图形 and the fig 21.2 caption uses 前景和背景 for the same figure-ground distinction. / grammar

## 第 164 行 — 成分残缺（major）
- 改前：`因此，缺陷的形状可以提供有关潜在神经损伤或闭塞的类型和位置的有价值线索（范围从视神经变性，例如由于多发性硬化症、肿瘤、中风或身体创伤）。`
- 改后：`因此，缺陷的形状可以提供有关潜在神经损伤或闭塞的类型和位置的有价值线索（从视神经变性，如多发性硬化症，到肿瘤、中风或身体创伤）。`
- 理由：The parenthetical has 范围从... with no matching 到...; the enumeration after 例如由于 cannot parse as a range of lesion types.
- 依据：English source: ranging from degeneration of the optic nerve, as in multiple sclerosis, to tumors, stroke, or physical trauma. / grammar

## 第 198 行 — 句式杂糅（minor）
- 改前：`术语“粒状”指的是这些层中的细胞体相对于大细胞或小细胞层的细胞体要小得多。`
- 改后：`术语“粒状”指这些层中的细胞体比大细胞或小细胞层的细胞体小得多。`
- 理由：指的是 requires a nominal object, but it is followed directly by a comparative predicate 要小得多, mixing two constructions.
- 依据：Standard Chinese grammar: 术语X指...; or 术语X指的是...这一事实. / grammar

## 第 224 行 — 术语翻译错误（major）
- 改前：`		如图~\ref{fig:21_14}和图~\ref{fig:21_15}~所示，小细胞膝状体神经元投射到 IVC$\beta$ 层，大细胞神经元投射到 IVC$\alpha$ 层，而\textit{粒状}神经元投射到上皮层的“斑块”。`
- 改后：`		如图~\ref{fig:21_14}和图~\ref{fig:21_15}~所示，小细胞膝状体神经元投射到 IVC$\beta$ 层，大细胞神经元投射到 IVC$\alpha$ 层，而\textit{粒状}神经元投射到上层的“斑块”。`
- 理由：上皮层 means epithelial layer; the source refers to the upper cortical layers, so 上皮 is a mistranslation of upper.
- 依据：English source: koniocellular neurons project to the blobs in the upper layers; line 526 uses 表层 for upper layers. / grammar

## 第 302 行 — 术语翻译错误（major）
- 改前：`		这些视网膜专题区域，包括早期视觉区域\textit{初级视觉皮层}、\textit{二级视觉皮层}和\textit{三级视觉皮层}，以及区域 V3A、V3B、V6、hV4、VO1、LO1、LO2 和\textit{五级视觉皮层}/\textit{内侧颞叶}，成对共享边界； 这些边界在枕骨极汇聚（在中央凹的代表处）。`
- 改后：`		这些视网膜拓扑区域，包括早期视觉区域\textit{初级视觉皮层}、\textit{二级视觉皮层}和\textit{三级视觉皮层}，以及区域 V3A、V3B、V6、hV4、VO1、LO1、LO2 和\textit{五级视觉皮层}/\textit{内侧颞叶}，成对共享边界； 这些边界在枕骨极汇聚（在中央凹的代表处）。`
- 理由：专题 renders the topic component of retinotopic as subject/theme; the intended meaning is spatial topology.
- 依据：Line 347 uses 视觉拓扑图 and line 464 uses 视网膜拓扑组织 for the same retinotopic concept. / grammar

## 第 305 行 — 术语翻译错误（minor）
- 改前：`		许多视觉区域的功能特异性已得到证实：VO1 与颜色处理有关，外侧枕骨复合体（LO2，pLOC）编码物体形状，\textit{梭状回面孔区}编码面部，\textit{海马旁回}对位置的响应比对物体的响应更强烈，\textit{纹外体区域}对身体部位的响应比对物体的响应更强烈，并且\textit{五级视觉皮层}/\textit{内侧颞叶}参与运动处理。`
- 改后：`		许多视觉区域的功能特异性已得到证实：VO1 与颜色处理有关，外侧枕叶复合体（LO2，pLOC）编码物体形状，\textit{梭状回面孔区}编码面部，\textit{海马旁回}对位置的响应比对物体的响应更强烈，\textit{纹外体区域}对身体部位的响应比对物体的响应更强烈，并且\textit{五级视觉皮层}/\textit{内侧颞叶}参与运动处理。`
- 理由：枕骨 is the occipital bone; the visual area is named for the occipital lobe, not the bone.
- 依据：English source: lateral occipital complex (LOC/pLOC); line 297 uses 枕叶 for occipital lobe. / grammar

## 第 348 行 — 术语翻译错误（minor）
- 改前：`然而，在更高的层次上，感受野变得更大，映射更不精确，因此视觉主题组织成为描绘区域边界的可靠基础。`
- 改后：`然而，在更高的层次上，感受野变得更大，映射更不精确，因此视觉拓扑组织成为描绘区域边界的可靠基础。`
- 理由：主题 renders visuotopic as thematic; the context is cortical mapping, so the spatial term is required.
- 依据：English source: visuotopic organization; same sentence discusses maps and mapping boundaries. / grammar

## 第 410 行 — 错别字（major）
- 改前：`		环绕声有相反的响应。`
- 改后：`		环绕区有相反的响应。`
- 理由：环绕声 means surround sound (audio) and is an erroneous character for the receptive-field surround region.
- 依据：Caption context: 中心和周围区域; 环绕 outside should be the surround region, not sound. / grammar

## 第 454 行 — 语序不当（major）
- 改前：`外侧膝状体中的视网膜神经节细胞和神经元具有同心的中心环绕感受野，而皮层中的神经元虽然对对比度同样敏感，但也会分析轮廓。`
- 改后：`视网膜神经节细胞和外侧膝状体中的神经元具有同心的中心环绕感受野，而皮层中的神经元虽然对对比度同样敏感，但也会分析轮廓。`
- 理由：The locative 外侧膝状体中 incorrectly modifies retinal ganglion cells, which are in the retina, not in the lateral geniculate nucleus.
- 依据：English source: Retinal ganglion cells and neurons in the lateral geniculate nucleus have concentric center-surround receptive fields. / grammar

## 第 458 行 — 术语翻译错误（major）
- 改前：`细胞不是对载玻片上的图像有响应，而是对载玻片移动到位时的边缘有响应。`
- 改后：`细胞不是对幻灯片上的图像有响应，而是对幻灯片移动到位时的边缘有响应。`
- 理由：载玻片 is a microscope glass slide; Hubel and Wiesel presented projected slides (幻灯片), as the preceding line states.
- 依据：Line 456: 在展示包含各种图像的麻醉动物幻灯片时; English source: slide/transparency. / grammar

## 第 475 行 — 标点误用（minor）
- 改前：`		在此表面图中，人们发现了功能特定的细胞柱的重复叠加循环，如 B、C 和 D. B 中所示。`
- 改后：`		在此表面图中，人们发现了功能特定的细胞柱的重复叠加循环，如 B、C 和 D 中所示。`
- 理由：A stray period and duplicated B break the panel reference; the next panel label B belongs to the following sentence.
- 依据：Caption panels B, C, D are enumerated in this sentence; panel B is described in the next line. / grammar

## 第 478 行 — 术语翻译错误（minor）
- 改前：`		C. 一些列包含对刺激方向具有相似选择性的细胞。`
- 改后：`		C. 一些柱包含对刺激方向具有相似选择性的细胞。`
- 理由：列 means rows, but the cortical module described is a column; the following sentence explicitly says 柱的方向偏好.
- 依据：Caption context: 功能特定的细胞柱; English source: some columns contain cells with similar orientation selectivity. / grammar

## 第 553 行 — 搭配不当（minor）
- 改前：`与此同时，并行处理发生在处理不同子模态（如形状、颜色和运动）的纤维子集中，继续从视网膜开始的神经处理策略。`
- 改后：`与此同时，并行处理发生在处理不同子模态（如形状、颜色和运动）的纤维子集中，延续从视网膜开始的神经处理策略。`
- 理由：继续 does not collocate with 策略 as a strategy being carried on; 延续 is the idiomatic verb.
- 依据：Standard Chinese collocation: 延续...策略/传统. / grammar

## 第 587 行 — 标点误用（minor）
- 改前：`小细胞层中的神经元投射到皮层 IVC$\beta$ 层和第 6 层，大细胞层中的神经元投射到 IVC$\alpha$ 层和第六层，而\textit{粒状}神经元投射到第一层和第二层和第三层中的细胞色素氧化酶斑点。`
- 改后：`小细胞层中的神经元投射到皮层 IVC$\beta$ 层和第 6 层，大细胞层中的神经元投射到 IVC$\alpha$ 层和第六层，而\textit{粒状}神经元投射到第一层、第二层和第三层中的细胞色素氧化酶斑点。`
- 理由：Three parallel layers in one enumeration should be separated by an enumeration comma before 和, not by repeated 和.
- 依据：Style rule: enumeration of parallel items uses 顿号 with 和 before the last item. / grammar

## 第 609 行 — 术语翻译错误（major）
- 改前：`可以实现这种联系或绑定的一种方式是通过调整到多个属性的细胞。`
- 改后：`可以实现这种联系或绑定的一种方式是通过调谐到多个属性的细胞。`
- 理由：调整 means adjustment; neurons are tuned to attributes, for which the established term is 调谐.
- 依据：Line 666 uses 调谐到一系列波长 and line 681 uses 调谐曲线 for the same concept. / grammar

## 第 699 行 — 语序不当（minor）
- 改前：`		神经元最能激发的刺激方向可以被认为是一个线标签，当细胞快速激发时，它的活动表示存在具有该方向的刺激。`
- 改后：`		最能激发神经元的刺激方向可以被认为是一个线标签，当细胞快速激发时，它的活动表示存在具有该方向的刺激。`
- 理由：The subject and object are reversed: the stimulus excites the neuron, not the neuron excites the stimulus.
- 依据：Preceding sentence: 单个神经元对视野中刺激的特定方向做出最佳响应. / grammar

## 第 724 行 — 术语翻译错误（major）
- 改前：`合奏中的每个成员都可以参与由不同目标激活的不同合奏。`
- 改后：`集合中的每个成员都可以参与由不同目标激活的不同集合。`
- 理由：合奏 means a musical ensemble/performance; here ensemble means a neuronal population, so the term is mistranslated.
- 依据：Line 723 uses 一组神经元代表整个物体; English source: each member of an ensemble can participate in different ensembles. / grammar

## 第 772 行 — 搭配不当（minor）
- 改前：`这些包括调整方向、运动和目标深度（通过组合左眼和右眼输入获得）。`
- 改后：`这些包括对方向、运动和目标深度的选择性（通过组合左眼和右眼输入获得）。`
- 理由：Extracted features are selectivity for orientation, motion and depth; 调整方向 does not name a feature.
- 依据：Preceding clause: 视觉输入被重新组合以提取新的特征集; line 609/681 establish 调谐/选择性 terminology. / grammar
