"""A2, Chapter 13, fig:a2-13-sugar-strip (section 5), the four steps of mech:a2-13-sugar. One glucose crosses one cell of a villus. Not to scale."""

from _a2_13 import BLOOD, FAT, GUT, JUICE, LINING, hexagon, oval, say, sodium, w
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a2-13-sugar

W, H = 2.55, 1.5
L, R = 0.98, 1.78     # the sides of the cell
B, T = 0.14, 1.36
IN, OUT, PUMP = 0.98, 0.42, 0.94     # the heights of the carrier in the brush, the carrier at the right and the pump


def gate(c, x, y, fill="white"):
    """A carrier: two halves in the skin of the cell with a gap between them."""
    for s in (-1, 1):
        c.rounded_rect(x - 0.11, y + s * 0.10 - 0.055, x + 0.11, y + s * 0.10 + 0.055, 0.04, fill=fill, color="ink", width=1.0)


def scene(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 0.02), (L, 0.02), (L, H - 0.02), (0.02, H - 0.02)], fill=JUICE, color=None)
    # the next cells above and below, cut off by the panel
    for y0, y1 in ((0.02, B - 0.03), (T + 0.03, H - 0.02)):
        c.polygon([(L, y0), (R, y0), (R, y1), (L, y1)], fill=LINING, color=None)
    for k in range(9):
        y = B + 0.07 + k * (T - B - 0.14) / 8
        if abs(y - IN) > 0.17:
            c.segment((L - 0.17, y), (L + 0.02, y), color="ink", width=4.4)
            c.segment((L - 0.17, y), (L + 0.05, y), color=LINING, width=2.8)
    c.rounded_rect(L, B, R, T, 0.05, fill=LINING, color="ink", width=1.1)
    c.polygon([(2.02, 0.02), (2.53, 0.02), (2.53, H - 0.02), (2.02, H - 0.02)], fill=tint("energy", 0.72), color=None)
    c.segment((2.02, 0.02), (2.02, H - 0.02), color="ink", width=1.0)
    gate(c, L - 0.01, IN)
    gate(c, R, OUT)
    c.polygon(oval(R, PUMP, 0.13, 0.13), fill="accent", color="ink", width=1.0)


@figure("a2-13-sugar-strip", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="A strip of four panels. Each shows one cell of the lining with a brush on its left side, the gut at the left and a blood vessel at the right. Panel a: a "
            "pair of sugars is cut at the brush, and two sodium ions lie near. Panel b: a carrier in the brush lets one glucose and two sodium ions into the cell. "
            "Panel c: a pump on the right side throws sodium out and uses ATP. Panel d: a carrier on the right side lets the glucose out, and it enters the blood "
            "vessel.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        scene(c)
    # a: the pair is cut
    hexagon(a, 0.36, 0.52)
    hexagon(a, 0.56, 0.52, fill="white")
    a.segment((0.46, 0.34), (0.46, 0.70), color="accent", width=1.8)
    sodium(a, 0.42, 1.02)
    sodium(a, 0.58, 1.12)
    say(a, 0.30, 1.32, "gut")
    say(a, (L + R) / 2, 0.68, "cell")
    say(a, 2.28, 1.32, "blood")
    a.caption = "cut the pair"
    # b: one glucose and two sodium ions go in
    b.arrow((0.52, IN), (1.40, IN), width=1.4, color="accent")
    hexagon(b, 0.38, IN)
    sodium(b, 0.36, IN + 0.18)
    sodium(b, 0.36, IN - 0.18)
    hexagon(b, 1.52, IN, fill=FAT)
    sodium(b, 1.44, IN + 0.18)
    sodium(b, 1.44, IN - 0.18)
    b.caption = "in with sodium"
    # c: the pump
    d.arrow((1.62, PUMP), (1.98, PUMP), width=1.4)
    sodium(d, 1.50, PUMP + 0.12)
    sodium(d, 1.38, PUMP + 0.02)
    sodium(d, 1.50, PUMP - 0.10)
    sodium(d, 1.94, PUMP + 0.17)
    sodium(d, 1.94, PUMP - 0.17)
    hexagon(d, 1.28, 0.42)
    say(d, 1.38, 0.66, "ATP", color="accent")
    d.caption = "pump sodium out"
    # d: the glucose goes on
    e.arrow((1.46, OUT), (2.14, OUT), width=1.4, color="accent")
    hexagon(e, 1.34, OUT)
    hexagon(e, 2.28, OUT)
    e.caption = "on to the blood"
