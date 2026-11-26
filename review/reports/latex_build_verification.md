# 本地 XeLaTeX 构建验证报告

**被验证对象**：`neuro-review/`（分支 `review/translation-quality`，已完成 67/67 单元审阅、6,689 处修改）
**构建日期**：2026-11-25
**结论**：**构建成功**。1,579 页 A4 PDF，0 个编译错误，0 个未定义引用，交叉引用与文献表已收敛。

---

## 1. 环境构成

本机原先没有任何 TeX 发行版。`winget`、`choco` 可用，`scoop` 不存在；TinyTeX 在 Windows 上仅提供 `.exe` 安装器，无法脚本化，故选用 **MiKTeX**（支持按需自动装包，适合本项目依赖较杂的情况）。

| 组件 | 版本 | 说明 |
|---|---|---|
| MiKTeX | 25.12（per-user） | `winget install --id MiKTeX.MiKTeX -e --scope user`，约 3 分 37 秒 |
| MiKTeX-XeTeX | 4.16 | `xelatex` |
| Biber | 2.21 | `biber`，配合 `biblatex` + `gb7714-2015` |
| dvipdfmx | 20250413 | XeTeX 输出驱动 |
| latexmk | 随 MiKTeX 分发 | 需 Perl 才能运行 |
| Strawberry Perl | 5.40 | `latexmk` 的脚本引擎，装在 `C:\Strawberry\perl\bin` |

可执行文件目录：
`C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64`

已开启缺包自动安装：

```bash
initexmf --set-config-value=[MPM]AutoInstall=1
```

---

## 2. 依赖包补齐

首次编译在 `adforn.sty` 处中断，逐层补齐如下：

| 包 | 获取方式 | 备注 |
|---|---|---|
| `tex-gyre` | `mpm --install` | 正文字体 TeX Gyre Termes |
| `mhchem` | `mpm --install` | `\ce{}` 化学式 |
| `chemfig` | `mpm --install` | 结构式 |
| `adforn` / `pgfornament` | `mpm --install` | elegantbook 装饰花纹 |
| `biblatex` | `mpm --install` | 参考文献 |
| `biblatex-gb7714-2015` | `mpm --install` | 国标著录格式 |
| **`fixtounicode`** | **从 CTAN 源码构建** | MiKTeX 仓库中不存在 |

### `fixtounicode` 的特殊处理

`mpm` 报 "The requested package is unknown"，且 CTAN 上 `fixtounicode.sty` 为 404（只发布 `.dtx`/`.ins`/`.lua`）。手工构建：

```bash
# 1) 取源码
#    https://mirrors.ctan.org/macros/latex/contrib/fixtounicode/
#    → fixtounicode.ins、fixtounicode.dtx
# 2) 生成 .sty
xelatex fixtounicode.ins          # Codelines passed: 457
# 3) 装入 MiKTeX 用户树并刷新文件名库
cp fixtounicode.sty \
   /c/Users/admin/AppData/Local/Programs/MiKTeX/tex/latex/fixtounicode/
initexmf --update-fndb
kpsewhich fixtounicode.sty        # 应能解析到上述路径
```

> `$TEXMFHOME\tex\latex` 不会被 MiKTeX 自动注册，因此直接把 `.sty` 放进发行版用户树，而不是 `~/texmf`。

---

## 3. 构建流程

```bash
cd neuro-review
export PATH="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"

xelatex -interaction=nonstopmode -file-line-error neuro.tex   # 第一遍：生成 aux/bcf
biber   neuro                                                  # 生成 bbl
xelatex -interaction=nonstopmode -file-line-error neuro.tex   # 第二遍：引入文献、更新页码
xelatex -interaction=nonstopmode -file-line-error neuro.tex   # 第三遍：交叉引用收敛
```

`latexmk` 等价命令（需 Perl 在 PATH 中）：

```bash
PATH="/c/Strawberry/perl/bin:$PATH" latexmk -pdfxe neuro.tex
```

### 各遍结果

| 遍次 | 页数 | 错误 | 未定义引用 | 备注 |
|---|---|---|---|---|
| pass1 | — | 1 | — | `fixtounicode.sty` 缺失，`No pages of output` |
| pass2 | 1,520 | 0 | — | 无文献表 |
| biber + pass3 | 1,579 | 0 | 1 | `fig:61_7` |
| pass4 | 1,579 | 0 | 1 | 同上 |
| pass5 | 1,579 | 0 | 1 | 同上 |
| pass7 | 1,552 | 0 | 7 | **异常**：`.bcf` 变更后未重跑 biber，文献表被跳过，少 27 页 |
| biber + final1 | 1,579 | 0 | 0 | — |
| final2 | 1,579 | 0 | 0 | **收敛**：无需再跑，outline 稳定 |
| biber + v3_1 | 1,579 | 0 | 0 | 字形修复后，缺失字形 17 → **0** |
| v3_2 | 1,579 | 0 | 0 | **最终收敛**：0 错误 / 0 未定义 / 0 缺失字形 / 无需重跑 |

> **踩坑记录**：`pass6` 被超时中断，导致 `chap64.aux` 处于半写状态，`pass7` 读到不完整 aux 后报 7 个 chap64 未定义引用，并因 `.bcf` 变化而跳过文献表。**任何一遍 `xelatex` 被中断后，必须重跑 `biber` 再连跑两遍**，否则页数与引用都不可信。

---

## 4. 构建过程中发现并修复的缺陷

编译不只是"能出 PDF"，还暴露了三类此前审阅未覆盖的问题。

### 4.1 `fig:61_7` 标签绑定失效（1 处）

`chap61/chap61.tex` 的图 61.7 把 `\label` 写在了 `\begin{figure}` 行上，位于多段 `\caption{...}` **之前**：

```latex
\begin{figure}[htbp] \label{fig:61_7}      % ← 错误
	\caption{抗抑郁药在……作用。
	……
	在突触前神经元，……阻断。}
\end{figure}
```

此时 `\newlabel` 记录的是 `\caption@xref` 占位符而非编号，所有 `\ref{fig:61_7}` 都渲染成 `??`。

**修复**：把 `\label` 移到 `\caption{}` 之后，编号正确解析为 **61.6.3（第 1381 页）**。
全书扫描确认此写法仅此 1 处。

### 4.2 `羟色氨` → `羟色胺`（104 处，12 章）

`羟色氨` 不是汉语词，5-羟色胺（serotonin, 5-HT）才是规范译名。审阅后仍残留 104 处：

| 章 | 处数 | 章 | 处数 |
|---|---|---|---|
| chap53 | 42 | chap16 | 4 |
| chap40 | 24 | chap38 | 4 |
| chap61 | 14 | chap04 | 2 |
| chap14 | 5 | chap12 / chap31 / chap41 / chap20 | 各 1 |
| chap44 | 5 | | |

替换按后一字锚定，以保住唯一的合法近似词 `羟色氨酸`（5-HTP）：

```
羟色氨}  → 羟色胺}
羟色氨能 → 羟色胺能
羟色氨再 → 羟色胺再
```

字数不变，因此括号配平与 CJK 计数不变式均保持。工具：`src/review/fix_serotonin_term.py`。

### 4.3 字形缺失（13 处，17 个字符）

XeLaTeX 用文本字体排文本、用 `cmr10` 排数学。以下字符所在字体没有对应字形，PDF 里显示为**空白**：

| 位置 | 字符 | 原因 | 修复 |
|---|---|---|---|
| chap10（3 个图注） | `–` U+2013 | **写在数学环境内**：`$V_m – E_\text{K}$` | 改为 ASCII `-`（数学中即减号） |
| chap10（正文/图注） | `−` U+2212 | 同上：`$V_m − E_{\text{Na}}$`、`$V_h = −24$` | 改为 `-` |
| preface:1575 | `′` U+2032 | `3′,5′-monophosphate` | `3\ensuremath{'},5\ensuremath{'}-` |
| preface:955 | `Ⅱ` U+2161 | `蛋白激酶Ⅱ` | `蛋白激酶 II`（与同行英文 `kinase II` 一致） |
| chap16:648 | `Ⅱ` U+2161 | `血管紧张素Ⅱ` | `血管紧张素 II` |
| chap19:664 | `Ⅵ` U+2165 | `第Ⅵ层` | `第 VI 层` |
| chap31:434 | `∼` U+223C | `（•，强结合；∼，弱结合）` | `$\sim$` |

chap10 的 6 个 `–` 在日志中出现 6 次而非 3 次，是因为图注同时进入图目录，被排了两遍。

工具：`src/review/find_textmode_glyphs.py`（把数学段遮蔽后扫描文本模式中的可疑 Unicode 标点）。

---

## 5. 残留问题（不影响交付）

| 项目 | 数量 | 说明 |
|---|---|---|
| `Overfull \hbox` | 46 | 最大 20.8 pt（约 7 mm），仅 1 处超过 20 pt；中文长表格与不可断行术语所致 |
| `Underfull \hbox` | 1 | 单行拉伸 |
| 字体形状警告 | 2 | `TU/SimSun(0)/b/it`、`TU/KaiTi(0)/m/it` 未定义——宋体/楷体无斜体，粗斜体回退为正体 |
| 缺失字形 | **0** | 修复前 17 个（见 4.3） |
| 未定义引用 | **0** | `??` 全书为 0 |
| 编译错误 | **0** | — |

字体警告的成因是 `elegantbook.cls` 的 `chinesefont` 选项默认取 `ctexfont`，走系统字体（SimSun/SimHei），而这两款字体没有 italic 字形。属于排版观感问题，非错误。

---

## 6. 产物校验

用 `src/review/verify_pdf.py` 对 PDF 做结构校验：

```
pages              : 1579
size               : 205.4 MB          （插图原始体积合计 224.6 MB / 919 张，故体积正常）
CJK check          : 1579/1579 页含汉字
TOC                : 第 2 页
bibliography       : 第 1549 页
'??' / 原始标签页  : 无
缺失字形           : 0
```

抽样页渲染（`review/reports/pdf_samples/`）目视确认：

- PDF 第 1410 页（书内页码 1381）：图 61.7 插图、图注编号 **61.6.3**、图注用词 **5-羟色胺**（修复前为 `5-羟色氨` 且编号为 `??`）
- PDF 第 1481 页：词条行渲染为 `3′,5′-monophosphate (cGMP)`，撇号正常，无空白
- PDF 第 1406 页：正文 `如图61.6.3 所示` —— 交叉引用已解析

正文、页眉、页码、插图均正常，无空框、无出界。

---

## 7. 与 CI 的一致性

`.github/workflows/compile_with_latex_2025.yml` 使用 `xu-cheng/latex-action@v4`、`texlive_version: 2025`、`latexmk_use_xelatex: true`。

本地验证与该流程等价：同为 XeLaTeX + biber + 多遍收敛。差异在于本地用 MiKTeX 25.12 而非 TeX Live 2025，且 `fixtounicode` 为手工构建（TeX Live 内置该包，CI 无此问题）。

---

## 8. 复现

```bash
# 一遍到底（推荐，需 Perl）
cd neuro-review
PATH="/c/Strawberry/perl/bin:/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH" \
  latexmk -pdfxe neuro.tex

# 校验产物
python src/review/verify_pdf.py neuro.pdf

# 结构不变式
python src/review/validate.py --worktree .
python src/review/scan_mechanical.py
```

构建产物（`neuro.pdf`、`*.xdv`、`build_*.log`、抽样 PNG）已加入 `.gitignore`。

---

## 9. 语法审阅轮之后的重建（2026-11-26）

整章语法审阅落地 993 处改写（65 个 `.tex`，另有 65 条补丁因落在 figure/tabular 内部按规则隔离），随后按 `xelatex → biber → xelatex → xelatex` 完整重建。

| 项目 | 结果 |
|---|---|
| 退出码 | 三遍均 0 |
| 页数 | 1580（较上轮 1579 多 1 页，属文本长度变化） |
| 错误 `^! ` | 0 |
| `??` / 裸标签 | 无 |
| 缺字 | 无（补丁未引入任何新的 `– − ° ± → × ′ Ⅱ Ⅵ ∼`；静态扫描报的 361 处全在英文对照注释行，不参与排版） |
| 收敛 | pass2 与 pass3 页数一致，无需再跑 |
| 警告 | 仅 2 条字体形状警告（SimSun/KaiTi 无斜体），与上轮相同，非阻塞 |
| 产物 | `neuro.pdf` 205.4 MB（919 张图共 224.6 MB，体积正常） |

页面结构复核：1580/1580 页含汉字；目录起始于 PDF 第 2 页；参考文献在 PDF 第 1550 页；图 61.6.3（原 `fig:61_7`）编号正常解析——正文引用在 PDF 第 1407 页、图注在 1411 页、小节标题在 1412 页，图注文字已为 `5-羟色胺`。

抽检 PDF 第 1267 页（印刷页 1238）渲染正常：中文无缺字、术语斜体正确、`Mg²⁺`/`Ca²⁺` 上下标完整。

复现：

```bash
bash build_r3.sh
python src/review/verify_pdf.py neuro.pdf
python src/review/verify_applied_r3.py   # 逐条回读 .tex 复核补丁是否真落地
```
