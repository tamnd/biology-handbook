"""F7, Chapter 10, fig:f7-10-carrier. The three parts of a carrier and what is lost without each of them."""

from _f7_10 import BLUE, CODE, ORANGE, at, bow, card, gene, inch, lines, ring, rod, say  # noqa: F401
from bhb.figlib import figure, tint


@figure(
    "f7-10-carrier",
    size=(5.29, 3.5),
    alt=(
        "Left, a large grey ring that is open at the top. A blue piece with an arrowhead hangs above the gap: the place for the insert. An open circle at the lower right is the start of copying. "
        "A striped orange arrow at the lower left is the mark to choose by. Right, three cards. No start: a cell with one ring divides, and one of the two new cells has no ring. "
        "No mark: five cells look alike, and one of them holds a ring. No place: a ring whose striped orange arrow is cut in two by a blue piece."
    ))
def carrier(c):
    inch(c, 5.29, 3.5)
    x, y, r = 1.5, 1.5, 0.92
    bow(c, x, y, r, 30, 330, width=3.2)
    gene(c, x, y, r, 210, 292, 0.2, ORANGE, striped=True)
    c.circle(at(x, y, r, 128), 0.13, fill="white", color="ink", width=1.3)
    gene(c, x, y + 0.42, r, -28, 28, 0.2, BLUE)
    for s in (-1, 1):
        c.arrow((x + s * 0.44, y + r + 0.17), (x + s * 0.44, y + r - 0.08), width=1.0)
    lines(c, (x, y + r - 0.22), "a place for|the insert")
    lines(c, (x + 0.02, y - 0.14), "a mark to|choose by")
    c.segment((x - 0.42, y - 0.18), (x - 0.72, y - 0.2), width=0.7)
    lines(c, (2.36, 0.42), "the start|of copying")
    c.segment((2.3, 0.64), (2.25, 0.82), width=0.7)
    # what is lost without a part
    for k, (word, y0) in enumerate((("no start", 2.4), ("no mark", 1.26), ("no place", 0.12))):
        card(c, 3.12, y0, 5.21, y0 + 1.02)
        say(c, 3.22, y0 + 0.86, word, pos="right")
    yy = 2.4 + 0.42
    rod(c, 3.52, yy, 0.56, 0.32)
    ring(c, 3.52, yy, 0.09, insert=1, w=0.04, width=1.3, mark=False, start=False)
    c.arrow((3.88, yy), (4.2, yy), width=1.1)
    for dy, full in ((0.2, True), (-0.2, False)):
        rod(c, 4.62, yy + dy, 0.56, 0.32)
        if full:
            ring(c, 4.62, yy + dy, 0.09, insert=1, w=0.04, width=1.3, mark=False, start=False)
    yy = 1.26 + 0.38
    for k in range(5):
        px, py = 3.42 + 0.37 * k, yy + (0.14 if k % 2 else -0.14)
        rod(c, px, py, 0.5, 0.26, turn=0)
    ring(c, 3.42 + 0.37 * 3, yy + 0.14, 0.075, insert=1, w=0.035, width=1.2, mark=False, start=False)
    yy = 0.12 + 0.42
    bow(c, 4.16, yy, 0.3, -20, 200, width=2.2)
    gene(c, 4.16, yy, 0.3, 200, 236, 0.09, ORANGE, striped=True, blunt=True)
    gene(c, 4.16, yy, 0.3, 244, 296, 0.09, BLUE)
    gene(c, 4.16, yy, 0.3, 304, 340, 0.09, ORANGE, striped=True)
    c.circle(at(4.16, yy, 0.3, 135), 0.05, fill="white", color="ink", width=1.0)
