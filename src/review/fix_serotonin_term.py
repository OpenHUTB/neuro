"""Unify the serotonin term: 羟色氨 -> 羟色胺.

`羟色氨` is never a correct Chinese term; serotonin is 5-羟色胺 (5-HT) and
serotonergic is 5-羟色胺能.  One legitimate look-alike must survive untouched:
`羟色氨酸` (5-hydroxytryptophan, 5-HTP), which contains `羟色氨` as a prefix.

The replacement is therefore anchored on the following character:

    羟色氨}  -> 羟色胺}     (end of a \\textit group)
    羟色氨能 -> 羟色胺能    (serotonergic)
    羟色氨再 -> 羟色胺再    (reuptake)

Character count is preserved, so CJK-delta / brace-balance invariants hold.

Usage:  python src/review/fix_serotonin_term.py [--dry-run] [tex-root]
"""

from __future__ import annotations

import sys
from pathlib import Path

RULES = [
    ("\u7f9f\u8272\u6c28}", "\u7f9f\u8272\u80fa}"),      # 羟色氨}  -> 羟色胺}
    ("\u7f9f\u8272\u6c28\u80fd", "\u7f9f\u8272\u80fa\u80fd"),  # 羟色氨能 -> 羟色胺能
    ("\u7f9f\u8272\u6c28\u518d", "\u7f9f\u8272\u80fa\u518d"),  # 羟色氨再 -> 羟色胺再
]


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    root = Path(args[0] if args else ".")

    files = sorted(root.glob("chap*/*.tex")) + sorted(root.glob("chap0/*.tex"))
    grand = 0
    for f in files:
        text = f.read_text(encoding="utf-8")
        orig = text
        counts = {}
        for old, new in RULES:
            c = text.count(old)
            if c:
                counts[old] = c
                text = text.replace(old, new)
        if text == orig:
            continue
        n = sum(counts.values())
        grand += n
        print(f"{f.relative_to(root)}: {n}  " + " ".join(f"{k!r}x{v}" for k, v in counts.items()))
        if not dry:
            f.write_text(text, encoding="utf-8")

    print(f"\ntotal replacements: {grand}{' (dry run)' if dry else ''}")

    # residual audit: any 羟色氨 left must be the legitimate 羟色氨酸
    residue = 0
    for f in files:
        t = f.read_text(encoding="utf-8")
        idx = 0
        while (idx := t.find("\u7f9f\u8272\u6c28", idx)) != -1:
            tail = t[idx:idx + 5]
            residue += 1
            print(f"  remaining {f.name}: ...{tail}...")
            idx += 1
    print(f"remaining 羟色氨 occurrences (expect only 羟色氨酸): {residue}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
