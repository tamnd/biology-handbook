"""F5, Chapter 2, fig:f5-02-beetle-jar (07-beetles-in-a-jar.md). The stages of the flour beetle as boxes with arrows, and
three runs of the model of larvae, pupae and adults with the numbers of Dennis and co-workers (2001)."""

from _f5_02 import CODE, axes, beetles, sheet, smooth, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.58)
SKIN = tint("ink", 0.82)


def larva(c, x, y, s):
    """A slender larva with rings, head to the right."""
    top = [(-0.5, 0.0), (-0.42, 0.07), (-0.2, 0.13), (0.1, 0.13), (0.36, 0.1), (0.5, 0.04)]
    low = [(0.5, -0.03), (0.36, -0.07), (0.1, -0.05), (-0.2, -0.05), (-0.42, -0.05)]
    c.polygon([(x + s * a, y + s * b) for a, b in smooth(top + low)], fill=SKIN, color="ink", width=0.9)
    for k in range(8):
        a = -0.36 + 0.095 * k
        c.path([(x + s * a, y + s * 0.09), (x + s * (a + 0.012), y - s * 0.035)], color="muted", width=0.5)
    for a in (0.2, 0.27, 0.34):
        c.path([(x + s * a, y - s * 0.055), (x + s * (a + 0.02), y - s * 0.13)], color="ink", width=0.7)
    c.circle((x + s * 0.43, y + s * 0.035), 0.012 * s, fill="ink", color=None)


def pupa(c, x, y, s):
    """A pupa from the side: a thick head end with folded legs, and a pointed tail."""
    out = [(-0.45, -0.03), (-0.25, 0.1), (0.05, 0.17), (0.3, 0.16), (0.42, 0.05), (0.38, -0.08), (0.2, -0.13),
           (-0.05, -0.1), (-0.25, -0.05)]
    c.polygon([(x + s * a, y + s * b) for a, b in smooth(out)], fill=SKIN, color="ink", width=0.9)
    for k in range(5):
        a = -0.3 + 0.075 * k
        c.path([(x + s * a, y + s * (0.075 + 0.018 * k)), (x + s * (a + 0.01), y - s * 0.03)], color="muted", width=0.5)
    legs = [(0.24, 0.1), (0.1, 0.02), (-0.04, -0.06), (0.1, -0.08), (0.24, -0.04)]
    c.path([(x + s * a, y + s * b) for a, b in smooth(legs, closed=False)], color="muted", width=0.6)
    c.circle((x + s * 0.35, y + s * 0.05), 0.013 * s, fill="ink", color=None)


def adult(c, x, y, s):
    """An adult from above, head to the right."""
    for a, b in ((-0.12, 1), (0.05, 1), (0.22, 1), (-0.12, -1), (0.05, -1), (0.22, -1)):
        leg = [(a, 0.12 * b), (a - 0.05, 0.2 * b), (a - 0.1, 0.24 * b)]
        c.path([(x + s * p, y + s * q) for p, q in leg], color="ink", width=0.8)
    wing = [(-0.46, 0.0), (-0.4, 0.09), (-0.2, 0.145), (0.05, 0.14), (0.12, 0.1), (0.12, -0.1), (0.05, -0.14),
            (-0.2, -0.145), (-0.4, -0.09)]
    c.polygon([(x + s * a, y + s * b) for a, b in smooth(wing)], fill=tint("ink", 0.55), color="ink", width=0.9)
    neck = [(0.12, 0.1), (0.2, 0.13), (0.3, 0.1), (0.3, -0.1), (0.2, -0.13), (0.12, -0.1)]
    c.polygon([(x + s * a, y + s * b) for a, b in smooth(neck)], fill=tint("ink", 0.55), color="ink", width=0.9)
    c.circle((x + s * 0.36, y), 0.07 * s, fill=tint("ink", 0.55), color="ink", width=0.9)
    c.segment((x - s * 0.46, y), (x + s * 0.12, y), color="ink", width=0.6)
    for b in (1, -1):
        c.path([(x + s * 0.41, y + s * 0.03 * b), (x + s * 0.47, y + s * 0.09 * b), (x + s * 0.53, y + s * 0.11 * b)],
               color="ink", width=0.7)


@figure("f5-02-beetle-jar", size=SIZE,
        alt="Three boxes with a larva, a pupa and an adult beetle, joined by solid arrows, with dashed arrows with a"
            " minus sign for the eating of eggs and pupae. Under it three rows of dots over 80 weeks: one settles near"
            " 20 larvae, one is irregular, and one has a peak every third step.")
def jar(c):
    sheet(c, *SIZE)
    words(c, 0.0, 3.32, "(a)", pos="right")
    y0, y1 = 2.0, 2.62
    boxes = [(0.42, larva, "larvae $L$"), (2.12, pupa, "pupae $P$"), (3.82, adult, "adults $A$")]
    for x, draw, name in boxes:
        c.rounded_rect(x, y0, x + 1.0, y1, 0.08, color="ink", width=1.0, fill="white")
        draw(c, x + 0.5, y0 + 0.4, 0.78)
        words(c, x + 0.5, y0 + 0.11, name)
    # the animals that move on
    c.segment((1.42, 2.31), (2.12, 2.31), width=1.1, arrow="->")
    c.segment((3.12, 2.31), (3.82, 2.31), width=1.1, arrow="->")
    top = 3.05
    c.path([(4.42, y1), (4.42, top), (0.8, top), (0.8, y1)], width=1.1, arrow="->")
    words(c, 2.62, top + 0.13, "eggs")
    # who eats whom: from the larvae and the adults to the eggs, from the adults to the pupae that hatch
    for pts in ([(1.2, y1), (1.2, top - 0.03)], [(4.08, y1), (4.08, top - 0.03)],
                [(4.3, y0), (4.3, 1.78), (3.47, 1.78), (3.47, 2.27)]):
        c.path(pts, width=0.9, dash="dashed", arrow="->", color="accent")
    for x, y in ((1.3, 2.84), (3.98, 2.84), (3.37, 1.95)):
        c.text((x, y), "$-$", color="accent")
    runs = [("(b)", 0.004619, 0.007629), ("(c)", 0.35, 0.96), ("(d)", 0.5, 0.96)]
    for k, (name, c3, d2) in enumerate(runs):
        x = 0.42 + 1.72 * k
        words(c, x - 0.42, 1.52, name, pos="right")
        f = axes(c, (0, 84), (0, 270), (x, 0.42, x + 1.2, 1.3), [(0, "0"), (40, "40"), (80, "80")],
                 [(0, "0"), (100, "100"), (200, "200")], "weeks", "larvae")
        pts = [f(2 * t, s[0]) for t, s in enumerate(beetles(c3, d2, 40))]
        c.path(pts, color="light", width=0.6)
        for p in pts:
            c.point(p, r=1.2)
