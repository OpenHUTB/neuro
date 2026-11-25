#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Per-unit token statistics for the review manifest.

Measures each review unit's payload with tiktoken (cl100k_base) plus
character/CJK/line counts, and reports the distribution overall, per part,
per level, per chapter, and per unit (CSV).

Usage:
    python src/review/token_stats.py            # write reports
    python src/review/token_stats.py --stdout   # print summary only
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
REVIEW = REPO / "review"
MANIFEST = REVIEW / "manifest.json"
OUT_MD = REVIEW / "reports" / "token_stats.md"
OUT_JSON = REVIEW / "reports" / "token_stats.json"
OUT_CSV = REVIEW / "reports" / "token_stats.csv"
OUT_CH_CSV = REVIEW / "reports" / "token_stats_by_chapter.csv"


def get_encoder():
    try:
        import tiktoken  # type: ignore
    except Exception:  # pragma: no cover - fallback
        print("ERROR: tiktoken unavailable; run: python -m pip install tiktoken",
              file=sys.stderr)
        raise SystemExit(2)
    return tiktoken.get_encoding("cl100k_base")


def is_han(ch: str) -> bool:
    o = ord(ch)
    return (
        0x4E00 <= o <= 0x9FFF
        or 0x3400 <= o <= 0x4DBF
        or 0xF900 <= o <= 0xFAFF
        or 0x20000 <= o <= 0x2FFFF
    )


def is_fullwidth_punct(ch: str) -> bool:
    o = ord(ch)
    return (
        0x3000 <= o <= 0x303F      # CJK symbols & punctuation
        or 0xFF00 <= o <= 0xFFEF   # halfwidth/fullwidth forms
        or o in (0x2018, 0x2019, 0x201C, 0x201D, 0x2026, 0x2014)
    )


def pct(values: list[int], p: float) -> float:
    """Linear-interpolated percentile on a sorted list."""
    if not values:
        return 0.0
    s = sorted(values)
    if len(s) == 1:
        return float(s[0])
    k = (len(s) - 1) * p / 100.0
    lo = int(k)
    hi = min(lo + 1, len(s) - 1)
    frac = k - lo
    return s[lo] + (s[hi] - s[lo]) * frac


def bucket_of(n: int) -> str:
    edges = [
        (500, "≤500"),
        (1000, "501–1000"),
        (1500, "1001–1500"),
        (2000, "1501–2000"),
        (3000, "2001–3000"),
        (4000, "3001–4000"),
        (6000, "4001–6000"),
        (8000, "6001–8000"),
    ]
    for upper, label in edges:
        if n <= upper:
            return label
    return ">8000"


BUCKET_ORDER = ["≤500", "501–1000", "1001–1500", "1501–2000",
                "2001–3000", "3001–4000", "4001–6000", "6001–8000", ">8000"]


def summarize(rows: list[dict], key: str) -> dict:
    toks = [r["tokens"] for r in rows]
    chars = [r["chars"] for r in rows]
    return {
        key: None,
        "units": len(rows),
        "tokens_total": sum(toks),
        "tokens_mean": round(statistics.mean(toks), 1) if toks else 0,
        "tokens_median": round(statistics.median(toks), 1) if toks else 0,
        "tokens_min": min(toks) if toks else 0,
        "tokens_max": max(toks) if toks else 0,
        "tokens_p90": round(pct(toks, 90), 1),
        "chars_mean": round(statistics.mean(chars), 1) if chars else 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stdout", action="store_true", help="print summary, no files")
    args = ap.parse_args()

    enc = get_encoder()
    units = json.loads(MANIFEST.read_text(encoding="utf-8"))

    rows: list[dict] = []
    for u in units:
        payload = u.get("payload", "")
        toks = len(enc.encode(payload)) if payload else 0
        chars = len(payload)
        han = sum(1 for c in payload if is_han(c))
        fw = sum(1 for c in payload if is_fullwidth_punct(c))
        lines = payload.count("\n") + (1 if payload else 0)
        rows.append({
            "unit_id": u["unit_id"],
            "part_id": u["part_id"],
            "chapter": u["chapter"],
            "chapter_title": u.get("chapter_title", ""),
            "level": u["level"],
            "heading": u.get("heading", ""),
            "lines": lines,
            "chars": chars,
            "han": han,
            "fullwidth_punct": fw,
            "tokens": toks,
            "tok_per_char": round(toks / chars, 3) if chars else 0.0,
            "tokens_per_line": round(toks / lines, 1) if lines else 0.0,
        })

    all_toks = [r["tokens"] for r in rows]
    total_tokens = sum(all_toks)

    overall = {
        "encoding": "cl100k_base",
        "units": len(rows),
        "tokens_total": total_tokens,
        "chars_total": sum(r["chars"] for r in rows),
        "han_total": sum(r["han"] for r in rows),
        "lines_total": sum(r["lines"] for r in rows),
        "tokens_mean": round(statistics.mean(all_toks), 1),
        "tokens_median": round(statistics.median(all_toks), 1),
        "tokens_stdev": round(statistics.pstdev(all_toks), 1),
        "tokens_min": min(all_toks),
        "tokens_max": max(all_toks),
        "p10": round(pct(all_toks, 10), 1),
        "p25": round(pct(all_toks, 25), 1),
        "p75": round(pct(all_toks, 75), 1),
        "p90": round(pct(all_toks, 90), 1),
        "p95": round(pct(all_toks, 95), 1),
        "p99": round(pct(all_toks, 99), 1),
        "tok_per_char": round(total_tokens / sum(r["chars"] for r in rows), 3),
    }

    # distribution buckets
    buckets = defaultdict(int)
    bucket_tokens = defaultdict(int)
    for r in rows:
        b = bucket_of(r["tokens"])
        buckets[b] += 1
        bucket_tokens[b] += r["tokens"]
    distribution = [
        {
            "bucket": b,
            "units": buckets.get(b, 0),
            "share_pct": round(100.0 * buckets.get(b, 0) / len(rows), 1),
            "tokens": bucket_tokens.get(b, 0),
            "tokens_share_pct": round(100.0 * bucket_tokens.get(b, 0) / total_tokens, 1),
        }
        for b in BUCKET_ORDER
    ]

    # per part
    by_part = []
    for pid in sorted({r["part_id"] for r in rows}):
        sub = [r for r in rows if r["part_id"] == pid]
        d = summarize(sub, "part_id")
        d["part_id"] = pid
        by_part.append(d)

    # per level
    by_level = []
    for lv in sorted({r["level"] for r in rows}):
        sub = [r for r in rows if r["level"] == lv]
        d = summarize(sub, "level")
        d["level"] = lv
        by_level.append(d)

    # per chapter
    by_chapter = []
    for ch in sorted({r["chapter"] for r in rows}):
        sub = [r for r in rows if r["chapter"] == ch]
        toks = [r["tokens"] for r in sub]
        by_chapter.append({
            "chapter": ch,
            "chapter_title": sub[0].get("chapter_title", ""),
            "part_id": sub[0]["part_id"],
            "units": len(sub),
            "tokens_total": sum(toks),
            "tokens_share_pct": round(100.0 * sum(toks) / total_tokens, 2),
            "tokens_mean": round(statistics.mean(toks), 1),
            "tokens_median": round(statistics.median(toks), 1),
            "tokens_max": max(toks),
            "chars": sum(r["chars"] for r in sub),
        })
    by_chapter.sort(key=lambda d: (d["chapter"] != "chap0",
                                   int(d["chapter"].replace("chap", "") or 0)))

    # outliers
    ranked = sorted(rows, key=lambda r: r["tokens"], reverse=True)
    top20 = ranked[:20]
    bottom10 = sorted(rows, key=lambda r: r["tokens"])[:10]

    # prompt overhead, where prompt files exist.
    # NOTE: prompt files are instruction templates that point at a file+line range;
    # they do NOT inline the payload. Real agent input = template + Read output
    # (= payload + line-number gutter).
    LINE_GUTTER = 6           # tokens per physical line for "  123→"
    prompt_tokens = {"grammar": [], "terms": []}
    agent_input = {"grammar": [], "terms": []}
    for r in rows:
        p = REVIEW / "prompts" / r["part_id"] / r["chapter"]
        gutter = LINE_GUTTER * r["lines"]
        for kind in ("grammar", "terms"):
            f = p / f"{r['unit_id']}__{kind}.md"
            if f.exists():
                n = len(enc.encode(f.read_text(encoding="utf-8")))
                prompt_tokens[kind].append(n)
                agent_input[kind].append(n + r["tokens"] + gutter)
    overhead = {}
    for kind, vals in prompt_tokens.items():
        if vals:
            overhead[kind] = {
                "prompts": len(vals),
                "mean": round(statistics.mean(vals), 1),
                "min": min(vals),
                "max": max(vals),
                "agent_input_mean": round(statistics.mean(agent_input[kind]), 1),
                "agent_input_total": sum(agent_input[kind]),
            }

    data = {
        "overall": overall,
        "distribution": distribution,
        "by_part": by_part,
        "by_level": by_level,
        "by_chapter": by_chapter,
        "top20": top20,
        "bottom10": bottom10,
        "prompt_overhead": overhead,
    }

    if not args.stdout:
        OUT_MD.parent.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        with OUT_CH_CSV.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(by_chapter[0].keys()))
            w.writeheader()
            w.writerows(by_chapter)

    # ---- markdown ----
    L: list[str] = []
    add = L.append
    add("# 每单元 token 统计（cl100k_base）\n")
    add(f"- 生成时间：{__import__('datetime').datetime.now():%Y-%m-%d %H:%M}")
    add(f"- 单元总数：**{overall['units']}**")
    add(f"- 正文总字符：{overall['chars_total']:,}（汉字 {overall['han_total']:,}）")
    add(f"- 正文总 token：**{total_tokens:,}**（平均 {overall['tok_per_char']} token/字符）\n")

    add("## 1. 总体分布\n")
    add("| 指标 | token 数 |")
    add("|---|---:|")
    for k, label in [
        ("tokens_mean", "平均值"), ("tokens_median", "中位数"),
        ("tokens_stdev", "标准差"), ("tokens_min", "最小值"),
        ("p10", "P10"), ("p25", "P25"), ("p75", "P75"),
        ("p90", "P90"), ("p95", "P95"), ("p99", "P99"),
        ("tokens_max", "最大值"),
    ]:
        add(f"| {label} | {overall[k]:,} |")
    add("")

    add("## 2. 分桶分布\n")
    add("| token 区间 | 单元数 | 占比 | token 合计 | token 占比 |")
    add("|---|---:|---:|---:|---:|")
    for d in distribution:
        add(f"| {d['bucket']} | {d['units']} | {d['share_pct']}% | "
            f"{d['tokens']:,} | {d['tokens_share_pct']}% |")
    add("")

    add("## 3. 按部分（part）\n")
    add("| 部分 | 单元数 | token 合计 | 平均 | 中位数 | 最小 | 最大 | P90 |")
    add("|---|---:|---:|---:|---:|---:|---:|---:|")
    for d in by_part:
        add(f"| {d['part_id']} | {d['units']} | {d['tokens_total']:,} | "
            f"{d['tokens_mean']:,} | {d['tokens_median']:,} | {d['tokens_min']:,} | "
            f"{d['tokens_max']:,} | {d['tokens_p90']:,} |")
    add("")

    add("## 4. 按层级（level）\n")
    add("| 层级 | 单元数 | token 合计 | 平均 | 中位数 | 最大 |")
    add("|---|---:|---:|---:|---:|---:|")
    for d in by_level:
        add(f"| {d['level']} | {d['units']} | {d['tokens_total']:,} | "
            f"{d['tokens_mean']:,} | {d['tokens_median']:,} | {d['tokens_max']:,} |")
    add("")

    add("## 5. 按章（chapter）\n")
    add("| 章 | 标题 | 部分 | 单元数 | token 合计 | 占比 | 平均 | 中位数 | 最大 |")
    add("|---|---|---|---:|---:|---:|---:|---:|---:|")
    for d in by_chapter:
        title = d["chapter_title"].replace("|", "\\|")
        add(f"| {d['chapter']} | {title} | {d['part_id']} | {d['units']} | "
            f"{d['tokens_total']:,} | {d['tokens_share_pct']}% | {d['tokens_mean']:,} | "
            f"{d['tokens_median']:,} | {d['tokens_max']:,} |")
    add("")
    ch_sorted = [d for d in by_chapter if d["chapter"] != "chap0"]
    ch_sorted.sort(key=lambda d: d["tokens_total"], reverse=True)
    add("按 token 量排前 5 的章："
        + "；".join(f"{d['chapter']}（{d['tokens_total']:,}）" for d in ch_sorted[:5]) + "。")
    add("排后 5 的章："
        + "；".join(f"{d['chapter']}（{d['tokens_total']:,}）" for d in ch_sorted[-5:]) + "。\n")

    if overhead:
        add("## 6. 单 agent 实际输入量\n")
        add("| 类型 | 提示词数 | 模板 token 均值 | 模板范围 | 含正文的实际输入均值 | 全书合计 |")
        add("|---|---:|---:|---|---:|---:|")
        for kind, d in overhead.items():
            add(f"| {kind} | {d['prompts']} | {d['mean']:,} | "
                f"{d['min']:,}–{d['max']:,} | {d['agent_input_mean']:,} | "
                f"{d['agent_input_total']:,} |")
        add("")
        tot_in = sum(d["agent_input_total"] for d in overhead.values())
        add(f"- 提示词只含任务说明 + 文件/行范围指针，**不内联正文**；agent 另用 Read 读取该行范围。")
        add(f"- 实际输入 ≈ 模板 + 正文 payload + 行号边框（约 6 token/行）。")
        add(f"- 全书 {len(rows)} 单元 × 2 个 agent（grammar + terms）的输入下限合计约 "
            f"**{tot_in:,} token**，不含输出、重试与多轮工具往返。\n")

    add("## 7. token 最多的 20 个单元\n")
    add("| # | unit_id | 部分 | 层级 | token | 行数 | 标题 |")
    add("|---:|---|---|---|---:|---:|---|")
    for i, r in enumerate(top20, 1):
        h = (r["heading"] or "").replace("|", "\\|")[:28]
        add(f"| {i} | `{r['unit_id']}` | {r['part_id']} | {r['level']} | "
            f"{r['tokens']:,} | {r['lines']} | {h} |")
    add("")

    add("## 8. token 最少的 10 个单元\n")
    add("| # | unit_id | 部分 | 层级 | token | 行数 | 标题 |")
    add("|---:|---|---|---|---:|---:|---|")
    for i, r in enumerate(bottom10, 1):
        h = (r["heading"] or "").replace("|", "\\|")[:28]
        add(f"| {i} | `{r['unit_id']}` | {r['part_id']} | {r['level']} | "
            f"{r['tokens']:,} | {r['lines']} | {h} |")
    add("")

    add("## 9. 说明\n")
    stubs = sum(1 for r in rows if r["tokens"] < 100)
    add(f"- 有 **{stubs}** 个单元不足 100 token，多为只有标题、正文完全落在下一级小节的 "
        "`\\section` 容器（如 `ch05_s001` 16 token），审阅时空转但成本可忽略。")
    add("- 长尾明显：P99 为 6,168 token，最大 11,558，前 20 个单元合计占全书 "
        f"{round(100.0 * sum(r['tokens'] for r in top20) / total_tokens, 1)}%。")
    add("- `tokens` 为单元 payload（含 LaTeX 标记、图注、注释）用 cl100k_base 编码的长度，"
        "与 OpenAI/Claude 类模型的输入计费口径接近。")
    add("- 单元切分按 `\\section` / `\\subsection` 边界，因此 token 分布随原文小节长度自然波动。")
    add("- 逐单元明细见 `review/reports/token_stats.csv`，机读数据见 `token_stats.json`。")
    add("")

    md = "\n".join(L)
    if args.stdout:
        print(md[:4000])
    else:
        OUT_MD.write_text(md, encoding="utf-8")
        print(f"wrote {OUT_MD.relative_to(REPO)}")
        print(f"wrote {OUT_JSON.relative_to(REPO)}")
        print(f"wrote {OUT_CSV.relative_to(REPO)}")
        print(f"wrote {OUT_CH_CSV.relative_to(REPO)}")
        print(f"units={overall['units']} total_tokens={total_tokens:,} "
              f"mean={overall['tokens_mean']} median={overall['tokens_median']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
