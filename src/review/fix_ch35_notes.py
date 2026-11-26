"""One-off: restore LaTeX command text in a notes field that JSON escape parsing damaged.

The agent emitted single backslashes (\\ref) which are valid JSON escapes for CR/FF,
so json.load turned them into control characters. Patch fields were unaffected; only the
informational notes string needs repair so reports read correctly.
"""
from __future__ import annotations

import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "review" / "units_ch_r3" / "P05" / "chap35" / "ch35_all__grammar.json"

BACKSLASH = chr(92)
CTRL_TO_LETTER = {chr(13): "r", chr(12): "f", chr(9): "t", chr(8): "b"}


def main() -> None:
    d = json.loads(P.read_text(encoding="utf-8"))
    n = d.get("notes", "") or ""
    out = []
    for ch in n:
        if ch in CTRL_TO_LETTER:
            out.append(BACKSLASH + CTRL_TO_LETTER[ch])
        else:
            out.append(ch)
    fixed = "".join(out)
    d["notes"] = fixed
    P.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print("repaired:", fixed[-120:])


if __name__ == "__main__":
    main()
