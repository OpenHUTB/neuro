"""Rebuild review/global/inventory.jsonl from all agent result files."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "review"


def main() -> None:
    rows, seen = [], set()
    for p in sorted((OUT / "units").rglob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        for item in d.get("inventory", []):
            key = (d.get("unit_id"), item.get("kind"), item.get("zh"), item.get("en"))
            if key in seen:
                continue
            seen.add(key)
            rows.append({"unit_id": d.get("unit_id"), **item})
    (OUT / "global").mkdir(parents=True, exist_ok=True)
    (OUT / "global" / "inventory.jsonl").write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in rows), encoding="utf-8")
    print(f"inventory rows: {len(rows)}")


if __name__ == "__main__":
    main()
