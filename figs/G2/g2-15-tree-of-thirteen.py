"""G2, Chapter 15, fig:g2-15-tree-of-thirteen (section 4). A tree by average likeness from the table of 1977."""

from _g2_15 import head, inch, joins, say, shares, w
from bhb.figlib import figure

W, H = w(1), 3.40
NAMES = ["yeast", "duckweed", "mouse", r"\textit{E. coli}", "green sulfur bacterium", r"\textit{Bacillus}", "diphtheria bacterium", "cyanobacterium", "chloroplast", "from sludge", "from cattle",
         "from the sea", "from mud"]
ORDER = [0, 1, 2, 9, 10, 11, 12, 4, 7, 8, 3, 5, 6]
X0, XS, TIP = 0.10, 5.6, 3.12


@figure("g2-15-tree-of-thirteen", size=(W, H), aspect="equal",
        alt="A tree that lies on its side, with its tips on the right. A scale below gives the share S at each join, from 0 at the left to 0.5 at the right. Three groups hang on long branches: yeast with "
            "duckweed and mouse, joined at 0.31; four methane makers, joined at 0.26, among them the pair from sludge and cattle at 0.51; and six bacterial ribosomes, joined at 0.21, in which the chloroplast "
            "sits beside the cyanobacterium at 0.31. The three groups meet close together, at 0.10 and 0.08.")
def tree(c):
    inch(c, W, H)
    y = {}
    row = H - 0.10
    for k, tip in enumerate(ORDER):
        if k in (3, 7):
            row -= 0.10
        y[tip] = row
        row -= 0.205
    x = {k: TIP for k in range(13)}
    kind = {k: "series1" if k < 3 else "series2" if k < 9 else "series4" for k in range(13)}
    size = {k: 1 for k in range(13)}
    for a, b, s, new in joins(shares()):
        x[new] = X0 + XS * s
        y[new] = (y[a] + y[b]) / 2
        kind[new] = kind[a] if kind[a] == kind[b] else "ink"
        size[new] = size[a] + size[b]
        for q in (a, b):
            c.path([(x[new], y[new]), (x[new], y[q]), (x[q], y[q])], color=kind[q], width=1.8)
        c.circle((x[new], y[new]), 0.028, n=16, fill=kind[new], color=None)
        r = round(s, 2)
        # the joins that the text names; the join at 0.10 has room on its right side only
        if new == 24 - 1:
            say(c, x[new] + 0.05, y[new], f"{r:.2f}", "right")
        elif new in (13, 24) or {a, b} == {7, 8} or (kind[new], size[new]) in (("series1", 3), ("series4", 4), ("series2", 6)):
            say(c, x[new] - 0.03, y[new] + 0.115, f"{r:.2f}", "left")
    c.path([(X0 - 0.06, y[new]), (x[new], y[new])], color="ink", width=1.8)
    for tip in ORDER:
        say(c, TIP + 0.05, y[tip], NAMES[tip], "right")
    for a, b, words, col in ((0, 2, "eukaryotes", "series1"), (9, 12, "methane|makers", "series4"), (4, 6, "bacteria", "series2")):
        c.path([(W - 0.80, y[a] + 0.09), (W - 0.80, y[b] - 0.09)], color=col, width=2.4)
        m = (y[a] + y[b]) / 2
        for k, word in enumerate(words.split("|")):
            head(c, W - 0.74, m + (0.09 if "|" in words else 0) - 0.19 * k, word, "right")
    base = 0.27
    c.path([(X0, base), (X0 + 0.5 * XS, base)], color="ink", width=0.9)
    for k in range(6):
        u = X0 + 0.1 * k * XS
        c.path([(u, base), (u, base - 0.05)], color="ink", width=0.8)
        say(c, u, base - 0.15, f"0.{k}" if k else "0")
    say(c, X0 + 0.5 * XS + 0.24, base - 0.15, "share $S$ at the join", "right")
