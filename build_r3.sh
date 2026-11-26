#!/usr/bin/env bash
# Round-3 rebuild: xelatex -> biber -> xelatex -> xelatex.
# biber is included even though patches should not touch \cite arguments, because
# the build chain invariant requires it after any .bcf change.
set -u

MIKTEX="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
export PATH="$MIKTEX:$PATH"

XE="$MIKTEX/xelatex.exe"
BIBER="$MIKTEX/biber.exe"
DIR="/d/codes/priciples_of_neural_science/neuro-review"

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

echo "== summary =="
for f in build_r3_pass1.log build_r3_pass2.log build_r3_pass3.log; do
  echo "$f: pages=$(grep -oE 'Output written on neuro.pdf \(([0-9]+) pages' "$f" | grep -oE '[0-9]+' | head -1) errors=$(grep -cE '^! ' "$f") undefined=$(grep -c 'undefined' "$f")"
done
ls -la neuro.pdf
echo "DONE"
