"""G2, Chapter 15, fig:g2-15-summary (summary.md). The chapter on one page."""

from _g2_15 import FAINT, GREY, chain, head, inch, rows, say, snake, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
PW, PH = 2.58, 1.74
AWAY = (("chimpanzee", 0), ("rabbit", 14), ("chicken", 45), ("frog", 80))


@figure("g2-15-summary", size=(W, H), aspect="equal",
        alt="Four panels. One code: a codon grid in small, 51 of 64 codons the same in all 27 tables. Hard to change: a chain with fifteen marked beads; one transfer RNA, all places at once. Three branches: "
            "a tree with bacteria, archaea and eukaryotes; the shares within 0.19 to 0.51 and between 0.05 to 0.14. One gene: three boxes on a line and, below, the counts of differences from the human chain: "
            "chimpanzee 0, rabbit 14, chicken 45, frog 80.")
def page(c):
    inch(c, W, H)
    at = [(0, H - PH), (W - PW, H - PH), (0, 0), (W - PW, 0)]
    for (x, y), name in zip(at, ("One code", "Hard to change", "Three branches", "One gene"), strict=True):
        c.rounded_rect(x + 0.01, y + 0.01, x + PW - 0.01, y + PH - 0.01, 0.05, fill=FAINT, color=GREY, width=0.7)
        head(c, x + PW / 2, y + PH - 0.15, name)
    # the codons as 16 columns of four, the changed ones in colour
    x, y = at[0]
    data = rows("code-tables", "codons.csv")
    n = {r["codon"]: int(r["tables_changed"]) for r in data}
    s = 0.145
    for i, a in enumerate("UCAG"):
        for j, b in enumerate("UCAG"):
            for k, d in enumerate("UCAG"):
                u, v = x + 0.12 + (4 * i + j) * s, y + 1.28 - (k + 1) * s
                c.path([(u, v), (u + s, v), (u + s, v + s), (u, v + s)], closed=True, fill="series3" if n[a + b + d] else "white", color="muted", width=0.5)
    say(c, x + PW / 2, y + 0.45, "51 of 64 codons: the same")
    say(c, x + PW / 2, y + 0.24, "in all 27 tables")
    # the chain
    x, y = at[1]
    marks = [int(r["number"]) for r in rows("beta-globin", "codons.csv") if r["codon"] == "CTG"]
    chain(c, snake(x + 0.15, x + PW - 0.15, y + 1.30, 147, 37, 0.19), marks, r=0.026, big=0.045, fill="series3")
    say(c, x + PW / 2, y + 0.45, "one transfer RNA,")
    say(c, x + PW / 2, y + 0.24, "15 places in this chain")
    # the tree
    x, y = at[2]
    a, b = x + 0.24, y + 1.00
    c.path([(a - 0.12, b), (a, b), (a, b + 0.20), (a + 0.30, b + 0.20)], color="ink", width=2.0)
    for v, col, words in ((1.36, "series1", "eukaryotes"), (1.06, "series4", "archaea"), (0.76, "series2", "bacteria")):
        k = a if v < 0.9 else a + 0.30
        c.path([(k, b if v < 0.9 else b + 0.20), (k, y + v), (x + 1.50, y + v)], color=col, width=2.0)
        say(c, x + 1.56, y + v, words, "right")
    say(c, x + PW / 2, y + 0.45, "$S$ within: 0.19 to 0.51")
    say(c, x + PW / 2, y + 0.24, "$S$ between: 0.05 to 0.14")
    # the gene and the differences
    x, y = at[3]
    m = y + 1.28
    c.path([(x + 0.18, m), (x + PW - 0.18, m)], color="dna", width=1.3)
    long = (PW - 0.36) / 1608
    for p, q in ((1, 142), (273, 495), (1346, 1608)):
        u, v = x + 0.18 + p * long, x + 0.18 + q * long
        c.path([(u, m - 0.09), (v, m - 0.09), (v, m + 0.09), (u, m + 0.09)], closed=True, fill=tint("dna", 0.45), color="ink", width=0.8)
    for k, (name, d) in enumerate(AWAY):
        v = y + 0.98 - 0.205 * k
        say(c, x + 1.02, v, name, "left")
        if d:
            c.path([(x + 1.10, v - 0.055), (x + 1.10 + d * 0.0135, v - 0.055), (x + 1.10 + d * 0.0135, v + 0.055), (x + 1.10, v + 0.055)], closed=True, fill="series3", color=None)
        say(c, x + 1.13 + d * 0.0135, v, str(d), "right")
    say(c, x + PW / 2, y + 0.15, "differences from your chain")
