"""F5, Chapter 12, fig:f5-12-opening-plate. A field of cells with two colours, and one cell drawn larger."""

import math

from _f5_12 import CODE, rod, shake, sheet, thread, w  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.1)
ONE, TWO = tint("series1", 0.45), tint("series2", 0.45)
CELLS = [(0.38, 2.6, 20, 0.52), (1.08, 2.64, -35, 0.85), (1.83, 2.58, 65, 0.48), (2.5, 2.68, 5, 0.2),
         (0.36, 1.98, -60, 0.2), (1.0, 2.06, 15, 0.5), (1.72, 1.95, -10, 0.82), (2.52, 2.08, 50, 0.52),
         (0.42, 1.3, 5, 0.8), (1.14, 1.42, 75, 0.46), (1.75, 1.33, 30, 0.18), (2.48, 1.42, -25, 0.8),
         (0.36, 0.68, 50, 0.5), (1.02, 0.78, -15, 0.16), (1.74, 0.7, -50, 0.54), (2.5, 0.76, 20, 0.84),
         (0.66, 0.24, -8, 0.8), (1.42, 0.22, 10, 0.5), (2.2, 0.24, -5, 0.22)]


@figure("f5-12-opening-plate", size=SIZE, aspect="equal",
        alt="A drawing of rod-shaped bacteria on a dark ground. Some cells show two colours in equal parts, some mostly the first and some mostly the second. One larger cell holds four wavy threads of the first colour, one of the second, and a circle of DNA with both genes.")
def opening_plate(c):
    wid, hei = sheet(c, *SIZE)
    c.rounded_rect(0.02, 0.02, 2.95, hei - 0.02, 0.08, fill=tint("ink", 0.12), color="ink", width=0.8)
    for x, y, turn, share in CELLS:
        rod(c, x, y, 0.17, 0.115, turn, share, ONE, TWO, edge="white", width=0.7)
    # the cell with the ring, drawn larger
    x0, y0 = 2.5, 1.42
    c.circle((x0, y0), 0.37, color="white", width=0.9)
    for s in (1, -1):
        c.segment((x0 + 0.2, y0 + s * 0.312), (3.3, hei / 2 + s * 1.18), color="muted", width=0.6)
    cx, cy = 4.15, hei / 2
    for q, look in ((0.92, dict(fill=tint("ink", 0.94), color="ink", width=1.6)), (0.86, dict(color="muted", width=0.5))):
        ring = [(cx + q * math.cos(math.radians(a)), cy + (0.4 if a <= 180 else -0.4) + q * math.sin(math.radians(a)))
                for a in list(range(0, 181, 3)) + list(range(183, 361, 3)) + [360]]
        ring.insert(61, (cx - q, cy - 0.4))
        c.polygon(ring, **look)
    # the circle of DNA with the two genes, as two thicker arcs
    r = 0.36
    for q in (r - 0.028, r + 0.028):
        c.circle((cx, cy), q, color="dna", width=0.8)
    for k in range(48):
        a = 2 * math.pi * k / 48
        c.segment((cx + (r - 0.028) * math.cos(a), cy + (r - 0.028) * math.sin(a)),
                  (cx + (r + 0.028) * math.cos(a), cy + (r + 0.028) * math.sin(a)), color="dna", width=0.4)
    for a0, col in ((55, "series1"), (235, "series2")):
        a = [math.radians(a0 + 70 * k / 20) for k in range(21)]
        c.polygon([(cx + (r + 0.055) * math.cos(t), cy + (r + 0.055) * math.sin(t)) for t in a]
                  + [(cx + (r - 0.055) * math.cos(t), cy + (r - 0.055) * math.sin(t)) for t in reversed(a)],
                  fill=col, color="ink", width=0.6)
        if col == "series2":
            for t in a[3:19:5]:
                c.circle((cx + r * math.cos(t), cy + r * math.sin(t)), 0.016, n=16, fill="white", color=None)
    for x, y, turn in ((-0.28, 0.86, 20), (0.33, 0.72, -25), (-0.5, 0.42, 70), (0.02, 0.58, 5)):
        thread(c, cx + x, cy + y, 0.42, turn, "series1", 1.8, 0.05, 2.5)
    x, y, turn = 0.05, -0.76, -12
    thread(c, cx + x, cy + y, 0.42, turn, "series2", 1.8, 0.05, 2.5)
