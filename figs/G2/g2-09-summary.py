"""G2, Chapter 9, fig:g2-09-summary. Six kinds of change, and what each does to the message and to the chain."""

from _g2_09 import CODE, EXON, PLUM, RNA, RNA_PALE, bar, cross, inch, say, tint  # noqa: F401
from bhb.figlib import figure

COLS = ("silent", "missense", "stop", "lost base", "splice", "promoter")
W = 0.68
NEW = "ink"


@figure(
    "g2-09-summary",
    size=(5.29, 2.75),
    alt=(
        "A table of drawings with six columns: silent, missense, stop, lost base, splice, promoter. Row gene: a cross marks the changed place, in an exon for the "
        "first four, at a border for splice, before the exons for promoter. Row message: three copies for silent and missense, one copy for stop and lost base, one that is too long "
        "for splice, one copy for promoter. Row chain: six pale beads for silent; one black bead among them for missense; three beads for stop; two pale and two black beads for lost base; "
        "the same for splice; six pale beads for promoter."
    ))
def summary(c):
    inch(c)
    for words, y in (("gene", 2.05), ("message", 1.35), ("chain", 0.55)):
        say(c, 0, y, words, pos="right", gap=0)
        if y < 2:
            c.path([(0, y + 0.35), (5.27, y + 0.35)], color="light", width=0.8)
    for k, name in enumerate(COLS):
        x = 1.02 + k * 0.785
        say(c, x, 2.55, name)
        # the gene: two exons, one intron
        y = 2.05
        c.path([(x - W / 2, y), (x + W / 2, y)], width=0.9)
        bar(c, x - 0.24, x - 0.02, y, 0.18)
        bar(c, x + 0.14, x + 0.34, y, 0.18)
        cross(c, x + {"splice": 0.01, "promoter": -0.31}.get(name, -0.13), y, 0.055)
        # the message
        n = {"silent": 3, "missense": 3}.get(name, 1)
        for j in range(n):
            h = 1.35 + (j - (n - 1) / 2) * 0.15
            a, b = x - 0.21, x + 0.01
            bar(c, a, b, h, 0.09)
            if name == "splice":
                bar(c, b, b + 0.1, h, 0.09, fill="white")
                b += 0.1
            bar(c, b, b + 0.2, h, 0.09)
        # the chain
        beads = {"missense": "001000", "stop": "000", "lost base": "0011", "splice": "0011"}.get(name, "000000")
        if name == "promoter":
            rows = 1
        else:
            rows = 1
        for j, bead in enumerate(beads):
            c.circle((x - 0.275 + 0.11 * j, 0.55), 0.05, fill=NEW if bead == "1" else PLUM, color="ink", width=0.7)
    say(c, 1.02, 0.2, "same")
    say(c, 1.02 + 0.785, 0.2, "one differs")
    say(c, 1.02 + 2 * 0.785, 0.2, "short")
    say(c, 1.02 + 3.5 * 0.785, 0.2, "wrong end")
    say(c, 1.02 + 5 * 0.785, 0.2, "few")
