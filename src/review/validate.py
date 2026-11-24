"""Validate LaTeX integrity of every chapter/glossary file in the worktree."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from texcheck import tex_issues


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--worktree", required=True)
    args = ap.parse_args()
    root = Path(args.worktree)
    files = sorted(root.glob("chap*/chap*.tex")) + sorted(root.glob("chap0/preface.tex"))
    report = {}
    for path in files:
        issues = tex_issues(path.read_text(encoding="utf-8"))
        if issues:
            report[str(path.relative_to(root))] = issues
    out = root / "review" / "validation.json"
    out.write_text(json.dumps({"files_checked": len(files), "issues": report},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"files_checked": len(files), "files_with_issues": len(report),
                      "issues": report}, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
