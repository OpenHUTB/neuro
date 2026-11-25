#!/usr/bin/env bash
# usage: run_one.sh <unit_id> <grammar|terms>
unit="$1"; kind="$2"
base="D:/codes/priciples_of_neural_science/neuro-review"
prompt="Read ${base}/review/prompts/P00/chap0/${unit}__${kind}.md and execute it exactly. Write the output JSON to the named path, then reply with only the status line."
outfile="${base}/review/units/P00/chap0/${unit}__${kind}.json"
log="${base}/review/_runner/logs/${unit}__${kind}.log"
rm -f "$outfile"
claude -p "$prompt" --allowedTools "Read,Write,Glob,Grep,Edit,PowerShell,Bash" --permission-mode acceptEdits --output-format json > "$log" 2>&1
if [ -f "$outfile" ]; then
  echo "[$unit $kind] OK_FILE"
else
  echo "[$unit $kind] NO_FILE rc=$? $(tail -c 200 "$log" | tr '\n' ' ')"
fi
