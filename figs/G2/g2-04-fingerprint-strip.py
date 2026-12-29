"""G2, Chapter 4, fig:g2-04-fingerprint-strip. Cut, field, solvent and colour: how a fingerprint is made."""

import numpy as np
from _g2_04 import CODE, HOT, PAPER, SHADE, SPOT, beads, head, inch, say, spot, tint  # noqa: F401
from bhb.figlib import BACK, figure

PANELS = 4
W, H, GAP = 1.2, 1.55, 0.165
SPOTS = [(0.2, 0.55), (0.2, 1.1), (0.45, 0.8), (0.45, 1.25), (0.72, 0.5), (0.72, 0.95), (0.98, 0.7), (0.98, 1.2)]


def scissors(c, x, y, s=0.17):
    """Open scissors whose blades point down to (x, y)."""
    for k in (1, -1):
        c.segment((x - 0.25 * s * k, y - 0.1 * s), (x + 0.45 * s * k, y + 1.35 * s), color="ink", width=1.1)
        c.circle((x + 0.58 * s * k, y + 1.68 * s), 0.3 * s, color="ink", width=1.0)


@figure(
    "g2-04-fingerprint-strip",
    size=(5.3, 2.3),
    alt=(
        "Four panels. 1, Cut: a chain of beads with scissors at three marked beads, and four pieces under it. 2, Field: a sheet "
        "with a row of spots between the plus pole at the left and the minus pole at the right. 3, Solvent: the sheet stands in "
        "a trough, and the spots have climbed to different heights. 4, Colour: the sheet with all spots in purple."
    ))
def fingerprint_strip(c):
    inch(c)
    at = [k * (W + GAP) for k in range(4)]
    for k, words in enumerate(("Cut", "Field", "Solvent", "Colour")):
        head(c, at[k], H + 0.2, rf"{k + 1}~~{words}", pos="right")
    x = at[0]
    pts = [(x + 0.06 + 0.1 * k, 1.13 + 0.035 * np.sin(1.3 * k)) for k in range(12)]
    hot = (2, 5, 9)
    beads(c, pts, r=0.046, hot=hot)
    for k in hot:
        scissors(c, pts[k][0] + 0.05, pts[k][1] + 0.08, 0.13)
    c.arrow((x + 0.6, 0.95), (x + 0.6, 0.72), color="muted", width=1.2)
    y, n = 0.5, 0
    for size, dx, dy in ((3, 0.0, 0), (3, 0.62, 0), (4, 0.0, -0.24), (2, 0.62, -0.24)):
        beads(c, [(x + 0.1 + dx + 0.1 * j, y + dy) for j in range(size)], r=0.046, hot=(size - 1,) if n < 3 else ())
        n += 1
    grey = "#9AA1AC"
    for k in (1, 2, 3):
        x = at[k]
        c.rounded_rect(x, 0.12, x + W, H, 0.02, fill=PAPER, color="muted", width=0.9, layer=BACK)
    x = at[1]
    for u in (0.2, 0.45, 0.72, 0.98):
        spot(c, x + u, 0.36, 0.08, 0.06, color=grey)
    c.text((x + 0.1, 0.0), "$+$", gap=0)
    c.text((x + W - 0.1, 0.0), "$-$", gap=0)
    c.path([(x + 0.52, 0.62), (x + 0.2, 0.62)], color="muted", width=1.1, arrow="->")
    c.path([(x + 0.68, 0.62), (x + 1.0, 0.62)], color="muted", width=1.1, arrow="->")
    x = at[2]
    c.polygon([(x - 0.06, -0.08), (x + W + 0.06, -0.08), (x + W + 0.06, 0.22), (x - 0.06, 0.22)], fill=tint("#2493B8", 0.6), color="#2493B8", width=0.9)
    for u, v in SPOTS:
        spot(c, x + u, v, 0.08, 0.06, color=grey)
    c.arrow((x + 0.585, 0.3), (x + 0.585, 1.4), color="#2493B8", width=1.3)
    x = at[3]
    for u, v in SPOTS:
        spot(c, x + u, v, 0.085, 0.065)
