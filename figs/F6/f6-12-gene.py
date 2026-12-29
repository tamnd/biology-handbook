"""F6, Chapter 12, fig:f6-12-gene (04-a-gene-in-a-small-world.md). Twelve copies of a gene, their parents, and one letter left."""

from _f6_12 import GENE, NEW, say, w
from bhb.figlib import figure

W, H = w(1), 3.52
DX, DY, R = 0.3075, 0.248, 0.088


@figure("f6-12-gene", size=(W, H), aspect="equal",
        alt="Seventeen columns of twelve circles with letters, generations 0 to 16. Column 0 has the letters a to"
            " l, column 16 only the letter b. A line joins each copy to its parent. Strong lines lead from the "
            "last column back to the one b of column 0.")
def gene(c):
    c.view(0, W, 0, H)
    at = lambda g, i: (0.185 + g * DX, 3.40 - (i + 0.5) * DY)
    kept = {16: set(range(12))}
    for g in range(16, 0, -1):
        kept[g - 1] = {GENE[g - 1][1][i] for i in kept[g]}
    for strong in (False, True):
        for g, (_, parents) in enumerate(GENE, start=1):
            for i, p in enumerate(parents):
                if (i in kept[g]) == strong:
                    a, b = at(g - 1, p), at(g, i)
                    c.path([(a[0] + R, a[1]), (b[0] - R, b[1])], color="accent" if strong else "muted", width=1.5 if strong else 0.55)
    for g, letters in enumerate(["abcdefghijkl"] + [t for t, _ in GENE]):
        for i, ch in enumerate(letters):
            c.circle(at(g, i), R, n=30, fill=NEW if ch == "b" else "white", color="ink", width=0.8 if i in kept[g] else 0.5)
            c.text(at(g, i), r"\strut\texttt{" + ch + "}")
        if g % 2 == 0:
            say(c, at(g, 0)[0], 0.30, str(g))
    say(c, W / 2, 0.11, "generation")
