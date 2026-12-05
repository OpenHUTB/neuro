#!/usr/bin/env bash
# Round-3 rebuild: xelatex -> biber -> xelatex -> xelatex.
# biber is included even though patches should not touch \cite arguments, because
# the build chain invariant requires it after any .bcf change.
# 批量编译并合成一个完整的 PDF 文档，最终输出 neuro_trans.pdf
set -u
# 默认使用 PATH 中的 xelatex / biber；
# 如需指定其他工具链，可通过环境变量覆盖，例如：
#   XE=/path/to/xelatex BIBER=/path/to/biber ./build_full_book.sh
XE="${XE:-xelatex}"
BIBER="${BIBER:-biber}"

# 以脚本所在目录作为构建目录，避免硬编码绝对路径
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$DIR" || exit 1
echo "== toolchain =="
"$XE" --version | head -2
"$BIBER" --version | head -1

run_xe () {
  local tag="$1"
  echo "== xelatex $tag =="
  "$XE" -interaction=nonstopmode -file-line-error neuro.tex > "build_r3_${tag}.log" 2>&1
  echo "exit=$? pages=$(grep -oE 'Output written on neuro.pdf \(([0-9]+) pages' "build_r3_${tag}.log" | grep -oE '[0-9]+' | head -1)"
  grep -cE '^! ' "build_r3_${tag}.log" || true
}

run_xe pass1
echo "== biber =="
"$BIBER" neuro > build_r3_biber.log 2>&1
echo "biber exit=$?"
run_xe pass2
run_xe pass3

# 最终产物重命名为 neuro_trans.pdf，中间文件仍沿用 neuro.*
mv -f neuro.pdf neuro_trans.pdf

echo "== summary =="
for f in build_r3_pass1.log build_r3_pass2.log build_r3_pass3.log; do
  echo "$f: pages=$(grep -oE 'Output written on neuro.pdf \(([0-9]+) pages' "$f" | grep -oE '[0-9]+' | head -1) errors=$(grep -cE '^! ' "$f") undefined=$(grep -c 'undefined' "$f")"
done
ls -la neuro_trans.pdf
echo "DONE"
