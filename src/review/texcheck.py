"""Shared LaTeX integrity checks for the translation-review pipeline."""
from __future__ import annotations

import re
from collections import Counter

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
CMD_RE = re.compile(r"\\[A-Za-z]+")
ENV_RE = re.compile(r"\\(begin|end)\{([a-zA-Z*]+)\}")


def strip_comments(text: str) -> str:
    out = []
    for line in text.splitlines(keepends=True):
        esc = False
        for i, ch in enumerate(line):
            if esc:
                esc = False
                continue
            if ch == "\\":
                esc = True
                continue
            if ch == "%" and not re.match(r"[0-9A-Fa-f]{2}", line[i + 1:i + 3]):
                out.append(line[:i])
                break
        else:
            out.append(line)
    return "".join(out)


def brace_balance(text: str) -> int:
    text = strip_comments(text)
    depth, esc = 0, False
    for ch in text:
        if esc:
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if depth < 0:
            return -1
    return depth


def env_balance(text: str) -> dict[str, int]:
    text = strip_comments(text)
    c = Counter()
    for kind, env in ENV_RE.findall(text):
        c[env] += 1 if kind == "begin" else -1
    return {k: v for k, v in c.items() if v != 0}


def commands(text: str) -> Counter:
    return Counter(CMD_RE.findall(strip_comments(text)))


def cjk_count(text: str) -> int:
    return len(CJK_RE.findall(text))


def tex_issues(text: str) -> list[str]:
    issues = []
    b = brace_balance(text)
    if b != 0:
        issues.append(f"brace_balance={b}")
    env = env_balance(text)
    if env:
        issues.append(f"unbalanced_env={env}")
    return issues


def compare(before: str, after: str, protected_ranges: list[list[int]] | None = None,
            cjk_delta: int = 45) -> list[str]:
    """Return reasons why `after` is not a safe revision of `before`."""
    issues = tex_issues(after)
    bl, al = before.splitlines(keepends=True), after.splitlines(keepends=True)
    if len(bl) != len(al):
        issues.append(f"line_count {len(bl)}->{len(al)}")
        return issues
    # Reference-critical commands must survive unchanged; other markup
    # (e.g. adding \textit when a term is first italicized) may change.
    ref_re = re.compile(r"\\(?:label|ref|cite|href|includegraphics|footnote)\b")
    if Counter(ref_re.findall(strip_comments(before))) != Counter(ref_re.findall(strip_comments(after))):
        issues.append("reference_command_changed")
    if cjk_count(after) - cjk_count(before) > cjk_delta or cjk_count(before) - cjk_count(after) > cjk_delta:
        issues.append(f"cjk_delta={cjk_count(after)-cjk_count(before)}")
    for a, b in protected_ranges or []:
        for n in range(a, b + 1):
            if n <= len(bl) and bl[n - 1] != al[n - 1]:
                issues.append(f"protected_line_changed:{n}")
                break
    return issues
