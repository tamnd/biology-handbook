"""G2, Chapter 11, fig:g2-11-both-ways (section 4), with ev:g2-11-both-ways. A scheme of the constructs of Banerji, Rusconi and Schaffner (1981)."""

from _g2_11 import GEN, REP, gene, head, inch, reading, say, wave
from bhb.figlib import BACK, FILL, figure, tint

from _g2_11 import STRAND

W, H = 5.29, 3.2
IN = 0.42 / 1000           # inches for one base pair
START = 1.62               # page x of the start of the gene
LINES = ((None, 0), (-1400, 1), (-1400, -1), (3300, 1), (3300, -1))


def piece(c, x, y, way):
    """The piece from the virus with its direction."""
    a, b = 0.17 * way, 0.11
    c.path([(x - a, y - b), (x + 0.2 * a, y - b), (x + a, y), (x + 0.2 * a, y + b), (x - a, y + b)], closed=True, fill=tint("series2", 0.40), color=REP, width=1.0, layer=FILL)


@figure("g2-11-both-ways", size=(W, H),
        alt="Five lines of DNA, each with a globin gene as a box and an arrow for its message. Line 1 has no other piece and a dashed arrow. In lines 2 and 3 an orange piece with an arrowhead stands 1,400 base "
            "pairs in front of the start, pointing right in line 2 and left in line 3. In lines 4 and 5 it stands 3,300 base pairs behind the start, pointing right and left. Lines 2 to 5 have full arrows.")
def ways(c):
    inch(c, W, H)
    x0, x1 = 0.46, 3.72
    head(c, 0.04, H - 0.12, "DNA in the cell", pos="right")
    head(c, 4.52, H - 0.12, "its message")
    for k, (at, way) in enumerate(LINES):
        y = 2.72 - 0.55 * k
        say(c, 0.16, y, str(k + 1))
        for j, d in enumerate((0.026, -0.026)):
            c.segment((x0, y + d), (x1, y + d), color=STRAND[j], width=1.4, layer=BACK)
        gene(c, START, START + 1300 * IN, y, "", fill=GEN, h=0.24)
        if at is not None:
            piece(c, START + at * IN, y, way)
        reading(c, START, START + 1300 * IN + 0.08, y - 0.21, on=at is not None)
        if at is None:
            say(c, 4.52, y, "hardly any")
        else:
            for m in range(3):
                wave(c, [(4.02 + 0.06 * m, y + 0.12 - 0.12 * m), (4.94 + 0.06 * m, y + 0.12 - 0.12 * m)], amp=0.028, waves=8, width=1.5)
    say(c, START + 650 * IN, 2.72 + 0.23, "globin gene")
    for at, y in ((-1400, 2.72 - 0.55), (3300, 2.72 - 3 * 0.55)):
        a, b = sorted((START, START + at * IN))
        if at < 0:
            say(c, (a + b) / 2 + 0.05, y + 0.22, "1,400")
        else:
            say(c, 2.72, y + 0.22, "3,300 from the start")
    say(c, (x0 + x1) / 2, 0.10, "distances in base pairs")
