"""G2, Chapter 4, fig:g2-04-what-a-gene-fixes. Insulin: one gene, one chain, two chains after the cuts. Haemoglobin: two
genes, two kinds of chain, one protein."""

from _g2_04 import CODE, DNA, HOT, PALE, box, head, inch, lines, say, tint  # noqa: F401
from bhb.figlib import figure

A, B, CUT = tint("#0D7F8C", 0.45), tint("#C85A12", 0.5), PALE
SULFUR = "#8A6D00"


def gene(c, y, words, col):
    box(c, 0, 0.95, y, 0.28, fill=DNA, color=DNA)
    c.text((0.475, y), r"\smash{" + words + r"}\vphantom{H}", gap=0, color="white")


@figure(
    "g2-04-what-a-gene-fixes",
    size=(5.3, 3.4),
    alt=(
        "Panel a, insulin: one gene, an arrow to one long chain in four parts S, B, C and A, and an arrow to the finished insulin, "
        "in which the short chain A lies over the longer chain B, joined by two bridges; S and C are cut away. Panel b, "
        "haemoglobin: two genes, alpha and beta, each with an arrow to its chain, and both chains come together in one protein of "
        "four chains, each with a haem."
    ))
def what_a_gene_fixes(c):
    inch(c)
    head(c, 0, 3.2, "(a)~insulin", pos="right")
    y = 2.6
    gene(c, y, "one gene", None)
    c.arrow((1.03, y), (1.33, y), color="muted", width=1.3)
    x, unit = 1.42, 1.95 / 110
    for n, words, col in ((24, "S", CUT), (30, "B", B), (35, "C", CUT), (21, "A", A)):
        box(c, x, x + n * unit, y, 0.24, fill=col, words=words)
        x += n * unit
    say(c, 1.42 + 0.975, y + 0.27, "one chain, 110")
    c.arrow((3.46, y), (3.76, y), color="muted", width=1.3)
    u = 3.95
    box(c, u + 0.1, u + 0.1 + 0.84, y + 0.2, 0.24, fill=A, words="A")
    box(c, u, u + 1.2, y - 0.2, 0.24, fill=B, words="B")
    for v in (0.25, 0.8):
        c.segment((u + v, y + 0.08), (u + v, y - 0.08), color=SULFUR, width=2.2)
    say(c, u + 0.6, y - 0.47, "two chains, 51")
    for v, w in ((1.42 + 12 * unit, "S"), (1.42 + 71.5 * unit, "C")):
        c.arrow((v, y - 0.16), (v, y - 0.36), color="muted", width=1.0)
    say(c, 1.42 + 0.85, y - 0.5, "S and C are cut away")
    c.segment((0, 1.82), (5.2, 1.82), color="light", width=0.8)
    head(c, 0, 1.62, "(b)~haemoglobin", pos="right")
    red = "#B23A2A"
    for y, words, col, n in ((1.1, "gene alpha", A, 141), (0.4, "gene beta", B, 146)):
        gene(c, y, words, None)
        c.arrow((1.03, y), (1.33, y), color="muted", width=1.3)
        box(c, 1.42, 1.42 + 1.42 * n / 146, y, 0.24, fill=col, words=str(n))
    c.arrow((2.95, 1.05), (3.6, 0.86), color="muted", width=1.3)
    c.arrow((2.95, 0.45), (3.6, 0.64), color="muted", width=1.3)
    for dx, dy, col in ((-1, 1, A), (1, 1, B), (-1, -1, B), (1, -1, A)):
        p = (4.45 + 0.29 * dx, 0.75 + 0.27 * dy)
        c.circle(p, 0.3, fill=col, color="ink", width=0.9)
        q = (p[0] + 0.06 * dx, p[1] + 0.05 * dy)
        c.polygon([(q[0] - 0.085, q[1] - 0.05), (q[0] + 0.045, q[1] - 0.05), (q[0] + 0.085, q[1] + 0.05), (q[0] - 0.045, q[1] + 0.05)], fill=red, color="white", width=0.6)
    say(c, 4.45, 0.02, "four chains, 574")
