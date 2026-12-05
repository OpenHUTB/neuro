#!/usr/bin/env bash
# 编译每个 chapx 目录下的 TeX 文件为同目录下的 <tex名>_trans.pdf。
#
# 用法：
#   ./build_chapters.sh                    # 编译 chap0、chap01..chap64 中所有 *.tex
#                                         # 输出 chap01_trans.pdf、chap07_trans.pdf 等
#   ./build_chapters.sh chap01 chap02      # 只编译指定章节目录
#   XE=/path/to/xelatex BIBER=/path/to/biber ./build_chapters.sh
#
# 处理规则：
#   - 章节片段（不含 \documentclass）：复用 neuro.tex 的导言区生成临时包装文档，
#     从项目根目录编译，保证 chapx/fig_* 等相对路径可解析。
#   - 独立文档（含 \documentclass，例如 pdftotex 生成的 *_source.tex）：
#     直接在所属 chapx 目录编译，保证 images/ 等相对路径可解析。
#   - 编译链：xelatex -> biber（存在 .bcf 时）-> xelatex -> xelatex。
#   - 辅助文件和日志放在临时目录，结束后清理；只把最终 PDF 以 <tex名>_trans.pdf
#     复制到 chapx 目录。
set -u

XE="${XE:-xelatex}"
BIBER="${BIBER:-biber}"

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT" || exit 1

NEURO="neuro.tex"
if [[ ! -f "$NEURO" ]]; then
  echo "未找到 $NEURO，无法提取导言区" >&2
  exit 1
fi

DOC_LINE="$(grep -n -m1 -F '\begin{document}' "$NEURO" | cut -d: -f1)"
if [[ -z "$DOC_LINE" ]]; then
  echo "$NEURO 中未找到 \\begin{document}" >&2
  exit 1
fi
PREAMBLE_END=$((DOC_LINE - 1))

TMP_DIR="$(mktemp -d)" || exit 1
trap 'rm -r "$TMP_DIR" 2>/dev/null || true' EXIT

echo "== toolchain =="
"$XE" --version | head -2 || true
"$BIBER" --version | head -1 || true

run_xe() {
  local workdir="$1" tex="$2" build_dir="$3" pass="$4"
  echo "== xelatex $pass: $tex =="
  ( cd "$workdir" && TEXINPUTS=".:$ROOT:${TEXINPUTS:-}" \
      "$XE" -interaction=nonstopmode -file-line-error \
      -output-directory="$build_dir" "$tex" ) > "$build_dir/$pass.log" 2>&1
  local status=$?
  if [[ $status -ne 0 ]]; then
    echo "xelatex 失败（$pass），日志末尾：" >&2
    tail -n 20 "$build_dir/$pass.log" >&2 || true
  fi
  return "$status"
}

run_biber() {
  local build_dir="$1" stem="$2"
  [[ -f "$build_dir/$stem.bcf" ]] || return 0
  echo "== biber: $stem =="
  "$BIBER" "$build_dir/$stem" > "$build_dir/biber.log" 2>&1
  local status=$?
  if [[ $status -ne 0 ]]; then
    echo "biber 失败：$stem" >&2
    tail -n 20 "$build_dir/biber.log" >&2 || true
  fi
  return "$status"
}

compile_tex() {
  local workdir="$1" tex="$2" build_dir="$3" stem="$4"
  run_xe "$workdir" "$tex" "$build_dir" pass1 || return 1
  run_biber "$build_dir" "$stem" || return 1
  run_xe "$workdir" "$tex" "$build_dir" pass2 || return 1
  run_xe "$workdir" "$tex" "$build_dir" pass3 || return 1
  if [[ ! -f "$build_dir/$stem.pdf" ]]; then
    echo "未生成 PDF：$build_dir/$stem.pdf" >&2
    return 1
  fi
}

chapters=()
if [[ $# -gt 0 ]]; then
  chapters=("$@")
else
  chapters=(chap0)
  for i in $(seq 1 64); do
    printf -v n "%02d" "$i"
    chapters+=("chap$n")
  done
fi

shopt -s nullglob
compiled=0
failed=0

for chapter_dir in "${chapters[@]}"; do
  if [[ ! -d "$chapter_dir" ]]; then
    echo "跳过不存在的目录：$chapter_dir"
    continue
  fi

  for tex in "$chapter_dir"/*.tex; do
    [[ -f "$tex" ]] || continue
    base="$(basename "$tex" .tex)"
    build_dir="$TMP_DIR/${chapter_dir}_${base}"
    mkdir -p "$build_dir"

    if grep -q -F '\documentclass' "$tex"; then
      # 独立文档：在所属目录编译，images/ 等相对路径以该目录为基准
      stem="$base"
      tex_arg="$base.tex"
      workdir="$chapter_dir"
    else
      # 章节片段：复用 neuro.tex 导言区，从项目根目录编译
      stem="wrapper"
      wrapper="$build_dir/wrapper.tex"
      # \include{chapx/...} 会在输出目录下按相同子路径写 aux，
      # 需预建该子目录，否则 xelatex 报 "I can't write on file"。
      mkdir -p "$build_dir/$chapter_dir"
      head -n "$PREAMBLE_END" "$NEURO" > "$wrapper"
      {
        printf '\\begin{document}\n'
        printf '\\mainmatter\n'
        printf '\\include{%s/%s}\n' "$chapter_dir" "$base"
        printf '\\printbibliography\n'
        printf '\\end{document}\n'
      } >> "$wrapper"
      tex_arg="$wrapper"
      workdir="$ROOT"
    fi

    if compile_tex "$workdir" "$tex_arg" "$build_dir" "$stem"; then
      cp -f "$build_dir/$stem.pdf" "$chapter_dir/${base}_trans.pdf"
      echo "OK: $chapter_dir/${base}_trans.pdf"
      compiled=$((compiled + 1))
    else
      echo "FAILED: $chapter_dir/$base.tex" >&2
      failed=$((failed + 1))
    fi
  done
done

echo "== summary =="
echo "compiled=$compiled failed=$failed"
if [[ $failed -gt 0 ]]; then
  exit 1
fi
echo "DONE"
