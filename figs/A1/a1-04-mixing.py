"""A1, Chapter 4, fig:a1-04-mixing (07-cards-and-chromosomes.md). Fusion with mixing in the four steps of mech:a1-04-fusion, with
two made-up groups of six genes."""

from _a1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a1-04-fusion

W, H = 2.55, 0.62
D, R, Y, PAD = 0.176, 0.06, 0.3, 0.05
MIXED = "dlldldlddldl"
assert MIXED.count("d") == 6 and MIXED[:6].count("d") == 3


def chromosome(c, x, genes):
    """A row of genes from x on: d is a dark round gene, l a light square one. Gives the right end."""
    x1 = x + D * len(genes) + 2 * PAD
    c.rounded_rect(x, Y - 0.12, x1, Y + 0.12, 0.12, color="ink", width=0.9, fill=tint("light", 0.55))
    for k, g in enumerate(genes):
        u = x + PAD + D * (k + 0.5)
        if g == "d":
            c.circle((u, Y), R, color="accent", width=0.8, fill="accent", n=24)
        else:
            c.polygon([(u - R, Y - R), (u + R, Y - R), (u + R, Y + R), (u - R, Y + R)], fill="white", color="ink", width=0.9)
    return x1


@figure("a1-04-mixing", size=(w(1), 1.95), panels=PANELS, cols=2,
        alt="Four panels with rows of genes. Two chromosomes, one with six dark round and one with six light square genes; they"
            " join, with a mark at the seam; they mix; the mixed row breaks into two parts, each with three dark and three"
            " light genes.")
def mixing(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    gap = W - 12 * D - 4 * PAD - 0.02
    chromosome(a, chromosome(a, 0.01, "d" * 6) + gap, "l" * 6)
    a.caption = "two chromosomes"
    x = (W - 12 * D) / 2 - PAD
    chromosome(b, x, "d" * 6 + "l" * 6)
    b.segment((W / 2, Y - 0.2), (W / 2, Y + 0.2), color="ink", width=1.4)
    b.caption = "they join"
    chromosome(d, x, MIXED)
    d.caption = "they mix"
    chromosome(e, chromosome(e, 0.01, MIXED[:6]) + gap, MIXED[6:])
    e.caption = "it breaks"
