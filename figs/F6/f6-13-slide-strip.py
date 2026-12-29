"""F6, Chapter 13, fig:f6-13-slide-strip (01-a-program-that-runs-all-night.md). A word slides along ten letters."""

from _f6_13 import code, head, say, tile, w
from bhb.figlib import figure, tint

GENOME, WORD = "GATTACAGAT", "ACA"
S = 0.31
W, H = w(1), 3.12


def compared(place):
    """The number of letters that the machine compares at one place."""
    n = 0
    for i, letter in enumerate(WORD):
        n += 1
        if GENOME[place + i] != letter:
            break
    return n


@figure("f6-13-slide-strip", size=(W, H), aspect="equal",
        alt="The letters G A T T A C A G A T in a row with the numbers 0 to 9 above. The word A C A lies below in five rows, "
            "each one letter further to the right. Place 0: one letter compared, no fit. Place 1: two letters. Place 2: one. "
            "Place 3: one. Place 4: three letters compared, all fit. The sum is 8.")
def slide_strip(c):
    c.view(0, W, 0, H)
    x0, top = 0.86, 2.44
    for i, letter in enumerate(GENOME):
        say(c, x0 + (i + 0.5) * S, top + S + 0.13, str(i), color="muted")
        tile(c, x0 + i * S, top, letter, S, S)
    say(c, x0 - 0.10, top + S / 2, "genome", pos="left")
    head(c, 4.64, top + 0.20, "letters")
    head(c, 4.64, top + 0.03, "compared")
    counts = [compared(p) for p in range(5)]
    assert counts == [1, 2, 1, 1, 3] and GENOME.find(WORD) == 4
    for p, n in enumerate(counts):
        y = top - 0.44 - 0.40 * p
        say(c, x0 - 0.10, y + S / 2, f"place {p}", pos="left")
        for i, letter in enumerate(WORD):
            x = x0 + (p + i) * S
            if i >= n:
                tile(c, x, y, letter, S, S, pale=True, edge=tint("ink", 0.75))
        for i, letter in enumerate(WORD[:n]):
            tile(c, x0 + (p + i) * S + 0.012, y + 0.012, letter, S - 0.024, S - 0.024, frame=1.8, edge="ink")
        code(c, 4.64, y + S / 2, str(n))
        if n == 3:
            say(c, x0 + (p + 3) * S + 0.10, y + S / 2, "all fit", pos="right")
    c.segment((4.44, 0.34), (4.84, 0.34), width=1.0)
    say(c, 4.36, 0.17, "sum", pos="left")
    code(c, 4.64, 0.17, str(sum(counts)))
