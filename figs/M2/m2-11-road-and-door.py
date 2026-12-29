"""M2, Chapter 11, fig:m2-11-road-and-door. From a droplet to the matrix, with the carnitine door in close-up. Not to scale."""

from _m2_11 import droplet, hexa, inch, lines, zigzag
from bhb.figlib import BACK, figure, tint


def carnitine(c, p, r=0.075):
    """Carnitine as a triangle."""
    x, y = p
    c.path([(x, y + r), (x + r, y - 0.8 * r), (x - r, y - 0.8 * r)], closed=True, fill="accent", color="accent", width=0.8, layer=5)


def acyl(c, p, on, n=6):
    """A short piece of a chain that runs to the left of its carrier: "coa" or "carnitine"."""
    x, y = p
    zigzag(c, (x - 0.17, y), n, step=-0.085, r=0.026, up=0.024, head=False, width=0.8)
    c.segment((x - 0.17, y - 0.024), (x - (0.075 if on == "coa" else 0.0), y), width=0.8, layer=3)
    hexa(c, p, r=0.085, word=None) if on == "coa" else carnitine(c, p)


def enzyme(c, x, y, w, h):
    c.rounded_rect(x - w, y - h, x + w, y + h, 0.06, fill=tint("protein", 0.62), color="protein", width=1.0, layer=2)


@figure(
    "m2-11-road-and-door",
    size=(5.35, 3.6),
    alt=(
        "Upper strip, from the left to the right: a fat droplet in a fat cell, where three plum enzymes cut the fat; the blood, where three"
        " fatty acids sit on a large protein, albumin; and a muscle cell with a mitochondrion. Lower strip, the door in close-up: two"
        " membranes. At the outer one a fatty acid changes from the hexagon of coenzyme A to the triangle of carnitine. It passes the inner"
        " membrane through a carrier while a triangle with nothing on it goes back. Inside it is on coenzyme A again. A bar marked malonyl-CoA"
        " closes the first enzyme."
    ))
def road(c):
    inch(c)
    # (a) the road
    y = 0.0
    c.rounded_rect(0.0, y - 0.55, 1.75, y + 0.55, 0.2, fill="white", color="ink", width=1.0, layer=BACK)
    droplet(c, (0.55, y), 0.4, n=30, fats=8)
    for k, dy in enumerate((0.27, 0.0, -0.27)):
        c.circle((1.11, y + dy), 0.075, n=24, fill=tint("protein", 0.5), color="protein", width=0.9, layer=4)
        c.text((1.11, y + dy), str(k + 1))
        zigzag(c, (1.32, y + dy), 5, step=0.075, r=0.022, up=0.022, width=0.7)
    c.polygon([(1.95, y - 0.55), (3.4, y - 0.55), (3.4, y + 0.55), (1.95, y + 0.55)], fill=tint("protein", 0.92), color=None, layer=BACK)
    for s in (-1, 1):
        c.segment((1.95, y + 0.55 * s), (3.4, y + 0.55 * s), width=1.6)
    c.spline([(2.35, y + 0.2), (2.65, y + 0.3), (2.98, y + 0.24), (3.08, y - 0.05), (2.9, y - 0.28), (2.6, y - 0.24), (2.32, y - 0.27), (2.25, y)],
             closed=True, fill=tint("protein", 0.62), color="protein", width=1.0, layer=2)
    for q in ((2.5, y + 0.13), (2.58, y - 0.13), (2.68, y + 0.02)):
        zigzag(c, q, 5, step=0.075, r=0.022, up=0.022, width=0.7)
    c.rounded_rect(3.6, y - 0.55, 5.25, y + 0.55, 0.2, fill="white", color="ink", width=1.0, layer=BACK)
    c.rounded_rect(4.0, y - 0.33, 5.05, y + 0.27, 0.27, fill=tint("accent", 0.9), color="accent", width=1.2, layer=2)
    c.path([(4.1, y + 0.1), (4.35, y + 0.12), (4.36, y - 0.14), (4.5, y - 0.15), (4.52, y + 0.12), (4.7, y + 0.12), (4.72, y - 0.14), (4.92, y - 0.12)],
           color="accent", width=1.0, layer=3)
    for a, b in ((1.72, 2.05), (3.32, 3.72)):
        c.arrow((a, y), (b, y), width=1.6)
    c.text((0.87, y + 0.7), "a fat cell")
    c.text((2.67, y + 0.7), "blood, with albumin")
    c.text((4.42, y + 0.7), "a muscle cell")
    c.segment((4.05, y - 0.35), (0.05, y - 0.98), color="accent", width=0.7, dash="densely dashed", layer=1)
    c.segment((5.0, y - 0.35), (5.25, y - 0.98), color="accent", width=0.7, dash="densely dashed", layer=1)
    # (b) the door
    t, b = -0.98, -2.42
    c.polygon([(0.0, b), (5.28, b), (5.28, t), (0.0, t)], fill="white", color="accent", width=0.9, layer=BACK)
    y1, y2 = -1.48, -2.0
    for a in (1.72, 3.52):  # the two membranes, upright
        c.polygon([(a - 0.05, b), (a + 0.05, b), (a + 0.05, t), (a - 0.05, t)], fill="#E3E6EA", color="muted", width=0.7, layer=1)
    enzyme(c, 1.72, y1, 0.13, 0.2)
    enzyme(c, 3.52, (y1 + y2) / 2, 0.15, 0.4)
    enzyme(c, 3.78, y1, 0.1, 0.16)
    acyl(c, (0.95, y1), "coa")
    acyl(c, (2.7, y1), "carnitine")
    acyl(c, (4.92, y1), "coa")
    c.arrow((1.12, y1), (1.5, y1), width=1.4)
    c.arrow((1.88, y1), (2.08, y1), width=1.4)
    c.arrow((2.84, y1), (3.32, y1), width=1.4)
    c.arrow((3.92, y1), (4.28, y1), width=1.4)
    c.path([(3.85, y2), (2.62, y2), (2.05, y2), (1.86, y1 - 0.24)], width=1.2, arrow="->", layer=4)
    carnitine(c, (2.62, y2))
    c.text((2.62, y2 - 0.2), "carnitine")
    c.text((0.86, t - 0.16), "outside")
    c.text((2.62, t - 0.16), "between")
    c.text((4.5, t - 0.16), "the matrix")
    lines(c, (0.72, -2.08), "malonyl-CoA|closes the door")
    c.segment((1.28, -1.92), (1.56, -1.72), color="accent", width=1.6, layer=5)
    c.segment((1.5, -1.64), (1.62, -1.8), color="accent", width=2.0, layer=5)
    lines(c, (4.55, -2.08), "beta oxidation|starts here")
