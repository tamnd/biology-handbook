"""G2, Chapter 9, fig:g2-09-count. The 549 changes of one letter in the 61 codons, by their place in the codon."""

from collections import Counter

from _g2_09 import B, CODE, CODON, FATE, bar, fate, inch, say
from bhb.figlib import figure


def count():
    n = Counter()
    for old in CODON:
        if CODON[old] != "*":
            for k in range(3):
                for b in set(B) - {old[k]}:
                    n[k, fate(old, old[:k] + b + old[k + 1 :])] += 1
    assert sum(n.values()) == 549
    return n


@figure(
    "g2-09-count",
    size=(5.29, 2.3),
    alt=(
        "Three bars of the same length, 183 changes each. First letter: 8 silent, 166 missense, 9 stop. Second letter: no silent, 176 missense, "
        "7 stop. Third letter: 126 silent, 50 missense, 7 stop. Silent is white, missense grey, stop black."
    ))
def bars(c):
    inch(c)
    n = count()
    x0, s = 1.05, 3.75 / 183
    x = x0
    for kind, w in (("silent", 0.95), ("missense", 1.2), ("stop", 0)):
        bar(c, x, x + 0.2, 2.1, 0.16, fill=FATE[kind])
        say(c, x + 0.2, 2.1, kind, pos="right", gap=4)
        x += w
    for k, words in enumerate(("first letter", "second letter", "third letter")):
        y = 1.65 - 0.52 * k
        say(c, 0, y, words, pos="right", gap=0)
        x = x0
        for kind in ("silent", "missense", "stop"):
            v = n[k, kind]
            if not v:
                continue
            bar(c, x, x + v * s, y, 0.34, fill=FATE[kind])
            if kind == "stop":
                say(c, x + v * s, y, f"${v}$", pos="right", gap=4)
            else:
                say(c, x + v * s / 2, y, f"${v}$")
            x += v * s
    c.path([(x0, 0.32), (x0 + 183 * s, 0.32)], color="muted", width=0.8)
    for v in (0, 183):
        c.path([(x0 + v * s, 0.29), (x0 + v * s, 0.35)], color="muted", width=0.8)
    say(c, x0 + 183 * s / 2, 0.17, "$183$ changes")
