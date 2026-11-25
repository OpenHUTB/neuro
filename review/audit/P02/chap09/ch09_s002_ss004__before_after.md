# ch09_s002_ss004 审阅改动

- 章：chap09 / 膜电位和神经元的被动电特性
- 小节：ce{Cl-} 也被主动运输
- 原文件行：360–390

## 第 361 行 — 术语翻译错误（minor）
- 改前：`到目前为止，为简单起见，我们忽略了氯化物（\ce{Cl-}）对静息电位的贡献。`
- 改后：`到目前为止，为简单起见，我们忽略了氯离子（\ce{Cl-}）对静息电位的贡献。`
- 理由：chloride here is the ion Cl- (explicitly glossed as \ce{Cl-}), which is 氯离子; 氯化物 denotes chloride compounds and misrepresents the referent.
- 依据：领域通行译法：Cl- = 氯离子；同段下文均以离子（Cl- 梯度、Cl- 通道）指称。 / grammar

## 第 363 行 — 搭配不当（minor）
- 改前：`结果，开放的 \ce{Cl-} 通道的存在将使膜电位偏向其能斯特电位。`
- 改后：`结果，\ce{Cl-} 通道的开放将使膜电位偏向其能斯特电位。`
- 理由：'开放的通道的存在' stacks a verbal modifier plus 的…的存在, which is redundant and unidiomatic; nominalizing the event as '通道的开放' reads naturally and keeps the meaning.
- 依据：汉语体例：以'……的开放'表达 channel opening 这一事件，避免'开放的……的存在'双重定语。 / grammar

## 第 364 行 — 搭配不当（minor）
- 改前：`\ce{Cl-} 转运蛋白通常使用存储在其他离子梯度中的能量（它们是协同转运蛋白）。`
- 改后：`\ce{Cl-} 转运蛋白通常使用储存在其他离子梯度中的能量（它们是协同转运蛋白）。`
- 理由：Energy is 储存 in Chinese; 存储 is reserved for data/information storage, so 使用存储……能量 is a collocation error.
- 依据：现代汉语搭配：储存能量／储存于梯度中；存储多用于数据。 / grammar

## 第 368 行 — 语序不当（minor）
- 改前：`一些转运蛋白将细胞内 \ce{Cl-} 增加到比 \ce{Cl-} 能斯特电位等于静息电位时被动达到更高的水平。`
- 改后：`一些转运蛋白将细胞内 \ce{Cl-} 增加到比 \ce{Cl-} 能斯特电位等于静息电位时被动达到的水平更高。`
- 理由：The comparative frame '增加到比……更高的水平' leaves 被动达到 dangling as a bare attributive before 更高的水平; moving the head noun after 达到 ('……达到的水平更高') restores the 比…更高 predicate structure.
- 依据：比较句结构：比 + 参照项 + 谓语（更高），参照项内部需完整的名词短语'达到的水平'。 / grammar

## 第 373 行 — 术语统一（minor）
- 改前：`\ce{Na+}-\ce{K+}-\ce{Cl-}协同转运蛋白与 \ce{Na+}-\ce{Ca^2+}交换剂的不同之处在于前者将所有 3 种离子沿同一方向转运，即它是一种协同转运蛋白。`
- 改后：`\ce{Na+}-\ce{K+}-\ce{Cl-}协同转运蛋白与 \ce{Na+}-\ce{Ca^2+}交换器的不同之处在于前者将所有 3 种离子沿同一方向转运，即它是一种协同转运蛋白。`
- 理由：exchanger 在本章统一作“交换器”（322、323、349、352、353、355 行，共 8 处），本行“交换剂”为孤例；“交换剂”在化学中多指交换树脂等药剂，指膜蛋白易生歧义。
- 依据：chap09:322、323、349、352、353、355；本章 交换器 8 : 交换剂 1（本行） / terms

## 第 383 行 — 标点误用（minor）
- 改前：`有趣的是：在早期神经元发育过程中，细胞倾向于主要表达 \ce{Na+}-\ce{K+}-\ce{Cl-} 协同转运蛋白。`
- 改后：`有趣的是，在早期神经元发育过程中，细胞倾向于主要表达 \ce{Na+}-\ce{K+}-\ce{Cl-} 协同转运蛋白。`
- 理由：'有趣的是' is an introductory adverbial phrase, not a lead-in that enumerates or explains; Chinese usage takes a comma, and the colon here breaks the sentence rhythm.
- 依据：标点体例：句首评注性短语后用逗号。 / grammar

## 第 362 行 — 术语统一（major）
- 改前：`然而，在大多数神经细胞中，跨细胞膜的 \ce{Cl-} 梯度受一种或多种主动转运机制控制，因此$E_\text{Cl}$不同于$V_r$。`
- 改后：`然而，在大多数神经细胞中，跨细胞膜的 \ce{Cl-} 梯度受一种或多种主动运输机制控制，因此$E_\text{Cl}$不同于$V_r$。`
- 理由：active transport 的规范译名为“主动运输”（术语表、初级/次级主动运输词条一致），本小节标题（360 行）亦作“主动运输”；本行“主动转运”与标题及术语表冲突，属同段内回退。
- 依据：preface.tex:169 active transport→主动运输；preface.tex:5707、6390；chap09:360、1024–1036 / terms
