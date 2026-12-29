"""G2, Chapter 7, fig:g2-07-summary. The chapter in four panels."""

from _g2_07 import CODE, GO, RED, bead, card, codon, cross, head, inch, say, stop_sign, tick  # noqa: F401
from bhb.figlib import figure, tint

W, H = 2.56, 1.27
BLUE = (tint("series1", 0.25), tint("series1", 0.6), tint("series1", 0.88))


def blank(c, x, y, n):
    for k in range(n):
        c.rounded_rect(x + k * 0.19 - 0.08, y - 0.1, x + k * 0.19 + 0.08, y + 0.1, 0.015, fill=tint("rna", 0.55), color="ink", width=0.9)


def strip(c, x, y, added):
    """Four words of three boxes with red boxes added, read again in threes."""
    row = []
    for k in range(12):
        if k in added:
            row.append(RED)
        row.append(BLUE[k % 3])
    for k, fill in enumerate(row):
        z = x + k * 0.112 + (k // 3) * 0.05
        c.rounded_rect(z - 0.052, y - 0.08, z + 0.052, y + 0.08, 0.012, fill=fill, color="series5" if fill == RED else "ink", width=0.7)


@figure(
    "g2-07-summary",
    size=(5.29, 2.75),
    alt=(
        "Four panels. Count: two boxes with the number 16 and a cross, three boxes with 64 and a tick, against the need of "
        "21. Break and mend: strips with one, two and three red letters, and only the third is in step at its end. Read: UUU "
        "with a bead Phe, AUG with a green mark and Met, UAG with a red stop sign. Compare: UGA with two arrows, one to stop "
        "in the cytosol and one to Trp in the mitochondrion."
    ))
def summary(c):
    inch(c)
    at = [(0, 1.42), (2.73, 1.42), (0, 0), (2.73, 0)]
    for (x, y), title in zip(at, ("Count", "Break and mend", "Read", "Compare"), strict=True):
        card(c, x, y, x + W, y + H)
        head(c, x + 0.08, y + H - 0.15, title, pos="right", gap=0)
    # count
    x, y = at[0]
    for k, (n, words) in enumerate(((2, "16"), (3, "64"))):
        yy = y + 0.86 - k * 0.32
        blank(c, x + 0.35, yy, n)
        c.arrow((x + 0.98, yy), (x + 1.3, yy), color="muted", width=1.0)
        say(c, x + 1.52, yy, words)
        (tick if k else cross)(c, x + 1.95, yy)
    say(c, x + W / 2, y + 0.18, "21 meanings are needed")
    # break and mend
    x, y = at[1]
    for k, added in enumerate(((2,), (2, 4), (2, 4, 6))):
        yy = y + 0.88 - k * 0.32
        strip(c, x + 0.2, yy, added)
        (tick if k == 2 else cross)(c, x + 2.25, yy)
    # read
    x, y = at[2]
    for k, word in enumerate(("UUU", "AUG", "UAG")):
        xx = x + 0.45 + k * 0.83
        codon(c, xx, y + 0.72, word)
        c.arrow((xx, y + 0.68), (xx, y + 0.5), color="muted", width=1.0)
    bead(c, x + 0.45, y + 0.28, "Phe", 0.18)
    bead(c, x + 1.28, y + 0.28, "Met", 0.18)
    c.path([(x + 0.9, y + 0.72), (x + 0.9, y + 0.92), (x + 1.03, y + 0.82)], color="ink", width=0.7, closed=True, fill=GO)
    stop_sign(c, x + 2.11, y + 0.28, 0.21)
    c.text((x + 2.11, y + 0.28), r"\smash{stop}\vphantom{H}")
    # compare
    x, y = at[3]
    codon(c, x + 0.45, y + 0.5, "UGA")
    c.arrow((x + 0.76, y + 0.64), (x + 1.08, y + 0.84), color="muted", width=1.0)
    c.arrow((x + 0.76, y + 0.56), (x + 1.08, y + 0.36), color="muted", width=1.0)
    stop_sign(c, x + 1.34, y + 0.88, 0.2)
    c.text((x + 1.34, y + 0.88), r"\smash{stop}\vphantom{H}")
    bead(c, x + 1.34, y + 0.32, "Trp", 0.18)
    say(c, x + 1.6, y + 0.88, "cytosol", pos="right", gap=0)
    say(c, x + 1.6, y + 0.32, "mitochondrion", pos="right", gap=0)
