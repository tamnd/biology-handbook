"""G2, Chapter 7, fig:g2-07-repeats. What the repeats UC and AAG spell."""

from _g2_07 import CODE, FIVE, PLUM, THREE, bead, inch, letters, say  # noqa: F401
from bhb.figlib import figure, tint

STEP = 0.152
GAP = 0.075


def message(c, x, y, seq, shift, names, fills):
    """The letters in threes, from the place `shift`, with a bead under each word."""
    lead = seq[:shift]
    if lead:
        letters(c, x + (3 - shift) * STEP, y, lead, STEP, 0.072, edge="muted")
    seq = seq[shift:]
    for k in range(0, len(seq), 3):
        x0 = x + (3 * STEP + GAP) * (k // 3 + (1 if shift else 0))
        word = seq[k:k + 3]
        letters(c, x0, y, word, STEP, 0.072)
        if len(word) == 3:
            bead(c, x0 + STEP, y - 0.24, names[k // 3 % len(names)], 0.165, fills[k // 3 % len(names)])
        last = x0 + (len(word) - 1) * STEP + 0.072
    c.text((x + ((3 - shift) * STEP if shift else 0) - 0.072, y + 0.1), FIVE, pos="left", gap=2)
    c.text((last, y + 0.1), THREE, pos="right", gap=2)


@figure(
    "g2-07-repeats",
    size=(5.2, 2.3),
    alt=(
        "Left, the message UCUCUCUCUCUC in threes: UCU, CUC, UCU, CUC, and below it the beads Ser, Leu, Ser, Leu. Right, the "
        "message AAGAAGAAGAAG three times, each shifted by one letter. The words are AAG with beads Lys, AGA with beads Arg, "
        "and GAA with beads Glu."
    ))
def repeats(c):
    inch(c)
    unit = 3 * STEP + GAP
    c.segment((STEP, 0.76), (STEP + 3 * unit, 0.76), color="ink", width=1.2)
    message(c, 0, 1.0, "UCUCUCUCUCUC", 0, ("Ser", "Leu"), (PLUM, tint("protein", 0.85)))
    for shift, name in enumerate(("Lys", "Arg", "Glu")):
        y = 1.72 - shift * 0.72
        first = 2.5 + (0 if shift == 0 else unit)
        n = 4 if shift == 0 else 3
        c.segment((first + STEP, y - 0.24), (first + STEP + (n - 1) * unit, y - 0.24), color="ink", width=1.2)
        message(c, 2.5, y, "AAGAAGAAGAAG", shift, (name,), (PLUM,))
