"""Structural sanity scan for a round of patch JSON files (read-only)."""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CMD_RE = re.compile(r"\\([A-Za-z]+)")


def main() -> None:
    units_root = ROOT / "review" / (sys.argv[1] if len(sys.argv) > 1 else "units_ch_r3")
    issues: collections.Counter = collections.Counter()
    rows: list[tuple] = []
    total = 0

    for f in sorted(units_root.rglob("*__grammar.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        uid = d.get("unit_id", f.stem)
        for p in d.get("patches", []):
            total += 1
            o = p.get("original", "")
            r = p.get("replacement", "")
            if "\n" in o or "\n" in r:
                issues["newline_in_patch"] += 1
                rows.append((uid, p.get("line_start"), "newline"))
            if p.get("line_start") != p.get("line_end"):
                issues["multiline_span"] += 1
                rows.append((uid, p.get("line_start"), "multi_span"))
            if not o.strip():
                issues["empty_original"] += 1
                rows.append((uid, p.get("line_start"), "empty_orig"))
            if o == r:
                issues["noop"] += 1
                rows.append((uid, p.get("line_start"), "noop"))
            if float(p.get("confidence", 0) or 0) < 0.6:
                issues["below_0.6"] += 1
                rows.append((uid, p.get("line_start"), "lowconf", p.get("confidence")))
            co = collections.Counter(CMD_RE.findall(o))
            cr = collections.Counter(CMD_RE.findall(r))
            if co != cr:
                issues["cmdset_change"] += 1
                rows.append((uid, p.get("line_start"), "cmd", sorted(cr - co), sorted(co - cr)))
            if o.count("{") != r.count("{") or o.count("}") != r.count("}"):
                issues["brace_delta"] += 1
                rows.append((uid, p.get("line_start"), "brace"))
            # a bare _ or ^ outside math is a classic LaTeX breaker
            for tok in ("_", "^"):
                if r.count(tok) != o.count(tok) and "$" not in r:
                    issues[f"bare_{tok}"] += 1
                    rows.append((uid, p.get("line_start"), f"bare_{tok}"))

    print(f"files scanned under {units_root.name}; patches={total}")
    print("issues:", dict(issues) or "none")
    for row in rows[:40]:
        print(row)


if __name__ == "__main__":
    main()
