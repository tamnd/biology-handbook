"""L1, Chapter 2, fig:l1-02-look-alikes. A saguaro of the Sonoran Desert and a candelabra tree of southern Africa beside a
person of 1.7 m, and what a hand lens shows on a rib. Outlines after photographs; the saguaro is drawn 10 m high and the
tree 7 m high (NPS: up to 15 m; Euphorbia ingens: 6 to 8 m)."""

import math

from _l1_02 import CODE, LEAF, SAND, lines, person, polar, rect, w  # noqa: F401
from bhb.figlib import figure, tint

M = 0.195                 # inches for 1 m
G = 0.34


def stem(c, pts, wide, edge=0.7, fill=LEAF, ribs=(-0.4, 0.0, 0.4)):
    """A thick stem along pts: a dark line, the green line over it, and thin lines for the ribs."""
    c.spline(pts, color="ink", width=72 * wide + 2 * edge, cap="round")
    c.spline(pts, color=fill, width=72 * wide, cap="round")
    for q in ribs:
        side = []
        for i, (x, y) in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            side.append((x - q * wide * (b[1] - a[1]) / d, y + q * wide * (b[0] - a[0]) / d))
        c.spline(side, color="ink", width=0.4)


def arm(x, y, out, up):
    """The line of an arm that leaves a stem at (x, y), goes out and turns up."""
    s = 1 if out > 0 else -1
    r = 0.13
    turn = [(x + out - s * r + s * r * math.sin(t), y + r - r * math.cos(t)) for t in (0.0, 0.5, 1.0, 1.57)]
    return [(x, y)] + turn + [(x + out, y + 0.5 * (r + up)), (x + out, y + up)]


@figure("l1-02-look-alikes", size=(w(1), 3.5), panels=2, aspect="equal", share=True, ratios=(1, 1),
        alt="Two tall green plants without leaves, each beside a person. Panel a: a saguaro, a thick ribbed"
            " column with a few arms, 10 metres high; a circle shows cushions with many spines on its rib. Panel"
            " b: a candelabra tree, 7 metres high, with a short trunk and many upright ribbed branches; a circle"
            " shows spines in pairs and a drop of white sap.")
def look_alikes(a, b):
    W, H = 2.6, 3.0
    for c in (a, b):
        c.view(0, W, 0, H)
        rect(c, 0.02, G - 0.1, W - 0.02, G, fill=SAND, color=None)
        c.segment((0.02, G), (W - 0.02, G), color="ink", width=0.8)
        person(c, 0.24, G, 1.7 * M)
    # the saguaro
    x = 0.86
    for p in (arm(x, G + 3.6 * M, -0.29, 0.62), arm(x, G + 4.4 * M, 0.31, 0.72)):
        stem(a, p, 0.085, ribs=(0.0,))
    stem(a, [(x, G + 0.02), (x, G + 5 * M), (x, G + 10 * M - 0.07)], 0.135)
    rect(a, x - 0.12, G - 0.098, x + 0.12, G - 0.006, fill=SAND, color=None)
    a.segment((x - 0.14, G), (x + 0.14, G), color="ink", width=0.8)
    # the candelabra tree
    x = 0.98
    for out, y0, up in ((-0.52, 2.3, 0.50), (-0.40, 2.6, 0.62), (-0.27, 2.9, 0.68), (-0.14, 3.1, 0.72), (0.52, 2.3, 0.50),
                        (0.40, 2.6, 0.62), (0.27, 2.9, 0.68), (0.14, 3.1, 0.72)):
        stem(b, arm(x, G + y0 * M, out, up), 0.055, edge=0.6, ribs=(0.0,))
    stem(b, [(x, G + 2.8 * M), (x, G + 5 * M), (x, G + 7 * M)], 0.055, edge=0.6, ribs=(0.0,))
    b.polygon([(x - 0.075, G), (x + 0.075, G), (x + 0.055, G + 3.1 * M), (x - 0.055, G + 3.1 * M)],
              fill=tint("membrane", 0.45), color="ink", width=0.7)
    # a rib through a lens
    for c, pair in ((a, False), (b, True)):
        cx, cy, r = 2.02, 1.62, 0.50
        c.circle((cx, cy), r, fill="white", color="ink", width=1.0)
        h = 0.47
        c.polygon([(cx - 0.17, cy - h), (cx + 0.10, cy - h), (cx + 0.10, cy + h), (cx - 0.17, cy + h)], fill=LEAF,
                  color=None)
        c.segment((cx + 0.10, cy - h), (cx + 0.10, cy + h), color="ink", width=0.8)
        c.segment((cx - 0.17, cy - h), (cx - 0.17, cy + h), color="ink", width=0.4)
        for k in range(3):
            y = cy - 0.29 + 0.29 * k
            p = (cx + 0.10, y)
            if pair:
                for ang in (28, -28):
                    c.segment(p, polar(*p, 0.12, ang), color="accent", width=1.3)
                c.circle(p, 0.018, fill="ink", color=None)
            else:
                for ang in range(-75, 76, 25):
                    c.segment(p, polar(*p, 0.15, ang), color="accent", width=0.9)
                c.circle(p, 0.04, fill=tint("ink", 0.6), color="ink", width=0.5)
        if pair:
            c.segment((cx - 0.10, cy + 0.02), (cx - 0.02, cy + 0.10), color="ink", width=1.0)
            c.spline([(cx - 0.06, cy + 0.05), (cx - 0.10, cy - 0.06), (cx - 0.06, cy - 0.11), (cx - 0.02, cy - 0.06)],
                     closed=True, fill="white", color="ink", width=0.6)
    lines(a, 2.02, 0.94, ["cushions with", "many spines"])
    lines(b, 2.02, 0.94, ["spines in pairs,", "white sap"])
    for c in (a, b):
        c.segment((2.48, 2.36), (2.48, 2.36 + 2 * M), color="ink", width=2.2)
        c.text((2.48, 2.36 + M), "2 m", pos="left", gap=4)
    a.text((1.3, 0.12), "\\strut Americas", color="mutedtext")
    b.text((1.3, 0.12), "\\strut Africa", color="mutedtext")
    a.caption = "saguaro, a cactus"
    b.caption = "candelabra tree, a euphorbia"
