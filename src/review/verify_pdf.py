"""Post-build verification of neuro.pdf.

Checks the artefact actually rendered: page count, TOC, bibliography, the
previously-broken cross-reference, and CJK text extraction.  Optionally renders
sample pages to PNG for visual inspection.

Usage:  python src/review/verify_pdf.py neuro.pdf [outdir]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pymupdf


def main() -> int:
    pdf = Path(sys.argv[1] if len(sys.argv) > 1 else "neuro.pdf")
    outdir = Path(sys.argv[2] if len(sys.argv) > 2 else "review/reports/pdf_samples")
    outdir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(pdf)
    n = doc.page_count
    print(f"file           : {pdf}")
    print(f"size           : {pdf.stat().st_size / 1048576:.1f} MB")
    print(f"pages          : {n}")
    print(f"metadata title : {doc.metadata.get('title')!r}")

    # ---- 1. CJK extraction sanity: every page should carry Han characters
    han = re.compile(r"[\u4e00-\u9fff]")
    empty_pages, low_cjk = [], []
    for i in range(n):
        t = doc[i].get_text()
        c = len(han.findall(t))
        if c == 0:
            empty_pages.append(i + 1)
        elif c < 20:
            low_cjk.append((i + 1, c))
    print(f"\nCJK check      : {n - len(empty_pages)}/{n} pages contain Han text")
    if empty_pages:
        print(f"  pages with no Han: {empty_pages[:12]}{' ...' if len(empty_pages) > 12 else ''}")
    if low_cjk:
        print(f"  pages with <20 Han: {low_cjk[:8]}{' ...' if len(low_cjk) > 8 else ''}")

    # ---- 2. structural landmarks
    def find_page(pattern: str, start: int = 0) -> int | None:
        rx = re.compile(pattern)
        for i in range(start, n):
            if rx.search(doc[i].get_text()):
                return i + 1
        return None

    toc_pages = [
        p for p in (
            find_page(r"^目\s*录"),
            find_page(r"^Contents"),
        ) if p
    ]
    print(f"\nTOC            : first found on page {toc_pages[:2] if toc_pages else 'NOT FOUND'}")

    bib_page = find_page(r"参考文献|References", int(n * 0.85))
    print(f"bibliography   : {bib_page if bib_page else 'NOT FOUND'}")

    # ---- 3. the previously broken reference
    # Match on the bare number: the PDF extracts the body reference as "如图61.6.3 所示"
    # (no space after 图) and the caption as "图61.6.3: ...", so a literal "图 61.6.3"
    # never matches and yields a false NOT FOUND.
    hits, samples = [], []
    for i in range(n):
        t = doc[i].get_text()
        if "fig:61_7" in t or "??" in t:
            hits.append(i + 1)
        if "61.6.3" in t:
            samples.append(i + 1)
    print(f"'??' / raw-label pages : {hits if hits else 'none'}")
    print(f"fig 61.6.3 (was fig:61_7) pages : {samples[:5] if samples else 'NOT FOUND'}")

    # ---- 4. render samples
    picks = sorted({p for p in (2, 30, *samples[:1], bib_page) if p and 1 <= p <= n})
    for p in picks:
        pix = doc[p - 1].get_pixmap(dpi=110)
        f = outdir / f"page_{p:04d}.png"
        pix.save(f)
        print(f"rendered       : {f}")

    doc.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
