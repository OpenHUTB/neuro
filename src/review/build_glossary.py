"""Parse the bilingual glossary and build per-unit glossary shards.

Writes review/glossary_index.json and review/glossary_hits/<unit_id>.json.
Does not modify chap0/preface.tex.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
NEURO = REPO
OUT = NEURO / "review"
HITS = OUT / "glossary_hits"

CHANGELOG_TERMS = [
    "神经元柱", "神经元列", "综合症", "综合征", "下颞", "颞下", "训练", "培训",
    "二维视图", "二维观点", "辨别", "歧视", "激活率", "发射频率", "区域", "领域",
    "面部识别块", "面部斑块", "视觉", "视力", "记录", "录音", "细胞", "单元格",
    "显著", "显着", "群体", "群", "种群", "目标识别", "对象识别", "低层", "低级",
    "中层", "中级", "高层", "高级", "记忆", "内存", "知觉恒常性", "感知恒定",
    "下行", "下降", "投射", "投影", "回路", "电路",
]


def clean_tex(text: str) -> str:
    """Flatten simple LaTeX markup into plain text."""
    for _ in range(3):
        text = re.sub(r"\\href\{[^}]*\}\{([^{}]*)\}", r"\1", text)
        text = re.sub(r"\\makecell(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\\(?:textit|emph|textbf|mathrm|text|mbox)\{([^{}]*)\}", r"\1", text)
    text = text.replace("\\\\", " ").replace("\\ ", " ")
    text = re.sub(r"\\[a-zA-Z]+", "", text)
    text = re.sub(r"[{}\[\]$]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_rows() -> list[dict]:
    lines = (NEURO / "chap0" / "preface.tex").read_text(encoding="utf-8").splitlines()
    rows: list[dict] = []
    buf: list[str] = []
    for lineno, line in enumerate(lines, 1):
        buf.append(line)
        if "&&" not in line:
            continue
        braces = line.count("{") - line.count("}")
        if braces != 0 or not line.rstrip().endswith("\\\\"):
            continue
        raw = " ".join(buf)
        buf = []
        left, right = raw.split("&&", 1)
        en, zh = clean_tex(left), clean_tex(right.replace("\\\\", "").strip())
        if not en or not zh:
            continue
        abbrs = re.findall(r"\(([^()]{1,20})\)", en)
        rows.append({"en": en, "zh": zh, "abbrev": abbrs, "source_line": lineno})
    return rows


def bigrams(text: str) -> set[str]:
    s = re.sub(r"[^\u4e00-\u9fff]+", "", text)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def tokens(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-zA-Z][a-zA-Z0-9-]{2,}", text.lower())}


def main() -> None:
    rows = parse_rows()
    OUT.mkdir(parents=True, exist_ok=True)
    HITS.mkdir(parents=True, exist_ok=True)
    (OUT / "glossary_index.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    inv: dict[str, set[int]] = defaultdict(set)
    for i, row in enumerate(rows):
        for key in bigrams(row["zh"]) | tokens(row["en"]):
            inv[key].add(i)
    manifest = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))
    for unit in manifest:
        text = unit["payload"]
        keys = bigrams(text) | tokens(text)
        scores: dict[int, int] = defaultdict(int)
        for key in keys:
            for i in inv.get(key, ()):
                scores[i] += 1
        best = sorted(scores, key=lambda i: (-scores[i], i))[:40]
        entries = [rows[i] for i in best]
        (HITS / f"{unit['unit_id']}.json").write_text(
            json.dumps({"unit_id": unit["unit_id"], "entries": entries,
                        "changelog_terms": CHANGELOG_TERMS},
                       ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"glossary entries: {len(rows)}; shards: {len(manifest)}")


if __name__ == "__main__":
    main()
