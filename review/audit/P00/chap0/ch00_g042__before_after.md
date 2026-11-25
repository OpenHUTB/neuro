# ch00_g042 审阅改动

- 章：chap0 / 专用名词中英对照表
- 小节：术语表第 42 段
- 原文件行：3736–3825

## 第 3786 行 — 术语翻译错误（major）
- 改前：`	lateral gastrocnemius (LG)  && 外侧胫骨后肌  \\`
- 改后：`	lateral gastrocnemius (LG)  && 外侧腓肠肌  \\`
- 理由：gastrocnemius 是腓肠肌，lateral gastrocnemius (LG) 应译「外侧腓肠肌」（或「腓肠肌外侧头」）；「胫骨后肌」是另一块肌肉 tibialis posterior 的译名，现译把词条指向了完全不同的肌肉。本表 2616 行 gastrocnemius (GAS) 已译「腓肠肌」，正文 chap32.tex 212 行「内侧腓肠肌」、chap31.tex 606 行「腓肠肌（外侧）」也印证此译法。
- 依据：preface.tex 2616 行 gastrocnemius=腓肠肌；chap31.tex 606 行「腓肠肌（外侧）」对应 lateral gastrocnemius；「胫骨后肌」为 tibialis posterior 的规范译名 / terms

## 第 3753 行 — 术语统一（minor）
- 改前：`	Laminin     &&  层连蛋白  \\`
- 改后：`	Laminin     &&  层粘连蛋白  \\`
- 理由：laminin 的通行译名为「层粘连蛋白」（全国科学技术名词审定委员会及细胞生物学教材用名），「层连蛋白」为少见异形。本书正文 chap48.tex 422–444 行、chap50.tex 285–294 行均作「层粘连蛋白」，仅本表及 chap48.tex 426 行、chap57.tex 735 行作「层连蛋白」，应按占绝对多数的译名统一。
- 依据：laminin 通行译名「层粘连蛋白」；chap48.tex 422/423/425/427/428/429/435–444 行、chap50.tex 285–294 行均为「层粘连蛋白」 / terms

## 第 3768 行 — 错别字（minor）
- 改前：`	\makecell[l]{large conductance voltage-and \\calcium-activated \ce{K+} \\(BK channels)}     &&  \href{https://baike.baidu.com/item/BK%20channel/16559581}{大电导钙激活钾离子通道}  \\`
- 改后：`	\makecell[l]{large conductance voltage- and \\calcium-activated \ce{K+} \\(BK channels)}     &&  \href{https://baike.baidu.com/item/BK%20channel/16559581}{大电导钙激活钾离子通道}  \\`
- 理由：英文复合修饰语漏一空格：“large conductance voltage- and calcium-activated …”，连字符后应有空格再接下词，否则读作 “voltage-and” 这一不存在的复合词。
- 依据：第 3768 行 makecell 内英文 “large conductance voltage-and \\calcium-activated \\ce{K+} (BK channels)”；同页上下词条均为分行的复合形容词（如第 3768 行 calcium-activated、第 3804 行 ventral portion） / grammar

## 第 3801 行 — 术语翻译错误（major）
- 改前：`	lateral intraparietal area (LIP)   && 侧顶叶  \\`
- 改后：`	lateral intraparietal area (LIP)   && 外侧顶内区  \\`
- 理由：lateral intraparietal area (LIP) 指顶内沟（intraparietal sulcus）外侧段的皮层小区，「侧顶叶」字面对应 lateral parietal（本表 3822 行即是「顶叶外侧」），丢掉了 intra- 这一关键限定，与整叶层级概念混淆。改「外侧顶内区」（亦作「顶内沟外侧区」）与本表及审阅记录中 intraparietal 系列译法一致：ch00_g006 已决定 AIP=「前顶内区」，本表 7576 行 VIP=「顶内沟腹侧区」。注：正文 chap25/34/35/56 多处仍作「侧顶叶」，采用本 patch 时需全书同步。
- 依据：intraparietal=顶内（顶内沟内）；preface.tex 3822 行 lateral parietal=顶叶外侧；ch00_g006 审阅决定 AIP=前顶内区；7576 行 VIP=顶内沟腹侧区；chap21.tex 335 行、chap35.tex 618 行亦出现「侧顶内（区）」异形 / terms

## 第 3804 行 — 术语翻译错误（major）
- 改前：`	\makecell[l]{lateral intraparietal area, \\ventral portion (LIPv)}   && 侧顶叶腹侧部  \\`
- 改后：`	\makecell[l]{lateral intraparietal area, \\ventral portion (LIPv)}   && 外侧顶内区腹侧部  \\`
- 理由：lateral intraparietal area, ventral portion (LIPv) 是 LIP 的腹侧部分，应随 3801 行 LIP 的修订作「外侧顶内区腹侧部」（亦作「顶内沟外侧区腹侧部」）；「侧顶叶腹侧部」与 3801 行同样把 intraparietal 误作 lateral parietal，且与 chap17.tex 723 行的同名译法需同步统一。
- 依据：同 g003；本表 3801/3804 行应保持系列一致；chap17.tex 723 行「侧顶叶腹侧部」为同一术语的另一处出现 / terms
