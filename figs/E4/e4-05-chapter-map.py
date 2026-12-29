"""E4, Chapter 5, fig:e4-05-chapter-map. The seven teaching sections. The small pictures are those of the figures, not to scale."""

import math

from _e4_05 import BAG, GREEN, RED, barrels, cut, red_thread, spiny, steroid, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55


def box(c, x, y, bw, bh, n, lines):
    """A box with its lower left corner at (x, y), its number and its title at the foot."""
    c.rounded_rect(x, y, x + bw, y + bh, 0.07, color="muted", width=0.8, fill="white")
    for i, s in enumerate(reversed(lines)):
        c.text((x + bw / 2, y + 0.13 + 0.165 * i), s, pos="center")
    c.text((x + 0.05, y + bh - 0.14), rf"\textbf{{{n}}}", pos="right")


@figure("e4-05-chapter-map", size=(W, H), aspect="equal",
        alt="Seven boxes with small pictures. Left: 1 a wall with spines, 2 threads in old shale, 3 fat that became stone. Arrows lead to "
            "4 a red alga from the Arctic. Below it 5, two guests that stayed. Boxes 4 and 5 lead to 6, when clocks and rocks disagree, and 6 to 7, was the billion boring?")
def chapter_map(c):
    c.view(0, W, 0, H)
    bw, bh = 1.56, 1.07
    ys = (2.42, 1.24, 0.06)
    box(c, 0.02, ys[0], bw, bh, 1, ["a wall with spines"])
    spiny(c, 0.80, ys[0] + 0.63, 0.25, n=20, long=0.055, wide=0.013, width=0.6)
    box(c, 0.02, ys[1], bw, bh, 2, ["threads in old shale"])
    barrels(c, 0.28, ys[1] + 0.62, 0.12, [0.15, 0.13, 0.16, 0.12, 0.17, 0.14, 0.15], spore=4)
    box(c, 0.02, ys[2], bw, bh, 3, ["fat that became stone"])
    steroid(c, 0.42, ys[2] + 0.50, 0.105, False, width=0.9)
    x4, h4 = 1.90, 1.58
    box(c, x4, 1.91, bw, h4, 4, ["a red alga", "from the Arctic"])
    red_thread(c, x4 + 0.55, 2.42, 0.92, 0.052, tall=0.046, wide_from=0.5, wide_half=0.09, width=0.4)
    cut(c, x4 + 1.08, 2.92, 0.22, 8, width=0.7)
    box(c, x4, 0.06, bw, h4, 5, ["two guests", "that stayed"])
    c.spline([(x4 + 0.78 + 0.62 * math.cos(t), 1.03 + 0.42 * math.sin(t)) for t in [k * math.pi / 8 for k in range(16)]], color="membrane",
             width=1.1, closed=True, fill=tint("membrane", 0.88))
    c.circle((x4 + 0.52, 1.05), 0.17, color="series1", width=0.9, fill=tint("series1", 0.80))
    for px, py, col in ((0.95, 1.20, GREEN), (0.98, 0.86, "series2")):
        c.spline([(x4 + px + 0.20 * math.cos(t), py + 0.085 * math.sin(t)) for t in [k * math.pi / 5 for k in range(10)]], color=col,
                 width=0.9, closed=True, fill=tint(col, 0.55))
    x6 = 3.74
    box(c, x6, 1.91, bw - 0.03, h4, 6, ["when clocks", "and rocks disagree"])
    c.circle((x6 + 0.48, 2.90), 0.27, color="ink", width=1.0, fill="white")
    c.path([(x6 + 0.48, 3.08), (x6 + 0.48, 2.90), (x6 + 0.60, 2.82)], color="ink", width=1.1)
    for k, sh in enumerate((0.25, 0.60, 0.40, 0.75)):
        c.polygon([(x6 + 0.90, 2.64 + 0.13 * k), (x6 + 1.36, 2.64 + 0.13 * k), (x6 + 1.36, 2.77 + 0.13 * k), (x6 + 0.90, 2.77 + 0.13 * k)],
                  fill=tint("muted", sh), color="muted", width=0.5)
    box(c, x6, 0.06, bw - 0.03, h4, 7, ["was the billion", "boring?"])
    c.segment((x6 + 0.16, 1.02), (x6 + 1.38, 1.02), color="ink", width=1.0)
    c.path([(x6 + 0.16 + 0.015 * k, 1.17 + (0.012 * math.sin(k) if k < 58 else 0.17 * math.sin(0.9 * (k - 57)))) for k in range(82)],
           color=BAG, width=1.1)
    for y in (2.95, 1.78, 0.62):
        c.arrow((1.60, y), (x4 - 0.03, {2.95: 2.95, 1.78: 2.35, 0.62: 2.10}[y]), color="ink", width=1.0)
    c.arrow((x4 + bw + 0.03, 2.70), (x6 - 0.03, 2.70), color="ink", width=1.0)
    c.arrow((x4 + bw + 0.03, 1.25), (x6 - 0.03, 2.05), color="ink", width=1.0)
    c.arrow((x6 + 0.76, 1.89), (x6 + 0.76, 1.67), color="ink", width=1.0)
