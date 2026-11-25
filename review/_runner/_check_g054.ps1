$ErrorActionPreference = 'Stop'
$jsonPath = 'D:\codes\priciples_of_neural_science\neuro-review\review\units\P00\chap0\ch00_g054__terms.json'
$texPath = 'D:\codes\priciples_of_neural_science\neuro-review\chap0\preface.tex'
$d = Get-Content -Raw -Encoding UTF8 $jsonPath | ConvertFrom-Json
$lines = Get-Content -Encoding UTF8 $texPath
Write-Output ("status={0} patches={1} inventory={2} conflicts={3}" -f $d.status, $d.patches.Count, $d.inventory.Count, $d.conflicts.Count)
foreach ($p in $d.patches) {
    $line = $lines[$p.line_start - 1]
    $count = 0
    $pos = 0
    while (($pos = $line.IndexOf($p.original, $pos)) -ne -1) { $count = $count + 1; $pos = $pos + 1 }
    Write-Output ("{0} line={1} count={2} rangeOk={3}" -f $p.id, $p.line_start, $count, (($p.line_start -ge 4824) -and ($p.line_start -le 4914)))
}
