"""Align a source's verse numbering to gold ids by content, in order (ENG-S4 mapping helper).

Editions number verses differently (an extra aphorism, two verses merged). Given the source's verses for one
unit and a reference translation already keyed by gold id (in gold order), find the best monotonic alignment:
each source verse maps to at most one gold id, order is kept, and unmatched items on either side are reported.
The result is an explicit table that goes into the source's TOML, so a person can audit every line.
"""
from __future__ import annotations

import re

STOP = set("that this with from which they their there these those have been being when then than into upon unto what whom whose also only even very more most such".split())


def stems(text: str) -> set[str]:
    return {w[:5] for w in re.findall(r"[a-z]{4,}", text.lower()) if w not in STOP}


def sim(a: set[str], b: set[str]) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def align(src: list[tuple[int, str]], ref: list[tuple[str, str]], gap: float = 0.1):
    """Global (Needleman-Wunsch) alignment. src: [(verse number, text)] in source order; ref: [(gold id, text)] in
    gold order. A pair scores its word-stem similarity; skipping an item on either side costs `gap`, so the
    alignment stays in order unless the content clearly shows an extra or a merged verse.
    Returns (pairs [(n, gold_id, score)], unmatched_src [n], unmatched_ref [gold_id])."""
    S = [stems(t) for _, t in src]
    R = [stems(t) for _, t in ref]
    n, m = len(src), len(ref)
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[""] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0], bt[i][0] = -gap * i, "up"
    for j in range(1, m + 1):
        dp[0][j], bt[0][j] = -gap * j, "left"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            options = ((dp[i - 1][j - 1] + sim(S[i - 1], R[j - 1]), "diag"),
                       (dp[i - 1][j] - gap, "up"), (dp[i][j - 1] - gap, "left"))
            dp[i][j], bt[i][j] = max(options)
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        mv = bt[i][j]
        if mv == "diag":
            pairs.append((src[i - 1][0], ref[j - 1][0], round(sim(S[i - 1], R[j - 1]), 2)))
            i, j = i - 1, j - 1
        elif mv == "up":
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    got_src = {p[0] for p in pairs}
    got_ref = {p[1] for p in pairs}
    return pairs, [k for k, _ in src if k not in got_src], [g for g, _ in ref if g not in got_ref]
