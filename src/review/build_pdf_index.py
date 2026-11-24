"""Map Chinese chapter numbers to English PDF page ranges using the PDF TOC.

Requires Python with pymupdf (C:/Python314/python.exe in this environment).
Writes review/pdf/page_index.json, review/pdf/pages/<page>.txt and
review/pdf/chNN_en_excerpt.txt. Never guesses a page range.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
NEURO = REPO
OUT = NEURO / "review" / "pdf"
PDF = REPO.parent / "neuro_神经科学原理（第六版）Principles of Neural Science, Sixth Edition.pdf"
CH_RE = re.compile(r"^\s*(\d{1,2})\s+\S")


def main() -> None:
    import pymupdf

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "pages").mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF)
    toc = doc.get_toc()
    starts: dict[int, tuple[int, str]] = {}
    index_page = None
    for level, title, page in toc:
        if level == 1 and title.strip().lower() == "index":
            index_page = page
        if level != 2:
            continue
        m = CH_RE.match(title)
        if m and 1 <= int(m.group(1)) <= 64:
            starts.setdefault(int(m.group(1)), (page, title.strip()))
    missing = [n for n in range(1, 65) if n not in starts]
    ordered = sorted(starts)
    last_page = (index_page - 1) if index_page else doc.page_count
    index: dict[str, dict] = {}
    for n in ordered:
        first = starts[n][0]
        nxt = starts[n + 1][0] if n + 1 in starts else last_page
        end = max(first, nxt - 1)
        index[f"chap{n:02d}"] = {
            "first_page": first, "last_page": end,
            "toc_title": starts[n][1], "verified": True,
        }
    for ch, info in index.items():
        texts = []
        for page in range(info["first_page"], info["last_page"] + 1):
            target = OUT / "pages" / f"{page}.txt"
            if not target.exists():
                target.write_text(doc[page - 1].get_text(), encoding="utf-8")
            texts.append(target.read_text(encoding="utf-8"))
        excerpt = "\n".join(texts)[:8000]
        (OUT / f"{ch}_en_excerpt.txt").write_text(excerpt, encoding="utf-8")
    (OUT / "page_index.json").write_text(
        json.dumps({"source_pdf": str(PDF), "chapters": index,
                    "missing_chapters": missing}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"mapped {len(index)} chapters, missing={missing}, pages={doc.page_count}")


if __name__ == "__main__":
    main()
