"""F12, Chapter 14, fig:f12-14-opening-plate (index.md). A bathroom cupboard with a card, a box of tablets and its leaflet."""

import numpy as np
from _f12_14 import FAINT, GREY, PALE, RED, SHADE, SOFT, box, card, line, put, strip, tint, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.40
WOOD = tint("#B48A5A", 0.70)
TILE = tint("#2493B8", 0.90)
X0, X1, Y0, Y1 = 1.55, 4.55, 1.22, 3.28
SHELF = 2.20


@figure("f12-14-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of an open bathroom cupboard with a mirror door. On the upper shelf stand a card with rows of stamps, a glass with two toothbrushes and a small brown bottle. "
            "On the lower shelf lie a box of tablets with a strip of ten, three of them used, and a long folded leaflet that hangs over the edge. Under the cupboard is a wash basin with a tap.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon(box(0, 0, W, H), fill=TILE, color=None)
    for x in np.arange(0.44, W, 0.88):
        c.path([(x, 0), (x, H)], color="white", width=1.2)
    for y in np.arange(0.55, H, 0.72):
        c.path([(0, y), (W, y)], color="white", width=1.2)
    # the cupboard and its open door
    c.polygon(box(X0, Y0, X1, Y1), fill=WOOD, color="ink", width=1.4)
    c.polygon(box(X0 + 0.09, Y0 + 0.09, X1 - 0.09, Y1 - 0.09), fill="white", color="ink", width=0.9)
    c.polygon([(X0, Y0), (X0, Y1), (0.42, Y1 - 0.20 + 0.32), (0.42, Y0 - 0.12)], fill=WOOD, color="ink", width=1.4)
    c.polygon([(X0 - 0.10, Y0 + 0.11), (X0 - 0.10, Y1 - 0.10), (0.54, Y1 - 0.02), (0.54, Y0 + 0.03)], fill=FAINT, color="ink", width=0.9)
    for a, b in (((0.72, 2.35), (1.12, 2.95)), ((0.72, 2.05), (1.28, 2.88)), ((1.05, 1.62), (1.30, 2.00))):
        c.path([a, b], color="white", width=2.0)
    c.circle((0.48, 2.20), 0.035, fill=GREY, color="ink", width=0.8)
    c.polygon(box(X0 + 0.09, SHELF - 0.06, X1 - 0.09, SHELF), fill=WOOD, color="ink", width=0.9)
    # the upper shelf: the card, the glass, the bottle
    card(c, put(1.92, SHELF, 0.98, angle=0), stamps=((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)))
    for x, t, col in ((3.12, -0.10, "accent"), (3.24, 0.13, GREY)):
        c.path([(x, SHELF + 0.05), (x + t, SHELF + 0.72)], color=col, width=2.6)
        c.polygon(put(x + t, SHELF + 0.72, 1.0, angle=-np.degrees(np.arctan2(t, 0.67)))(box(-0.03, 0.0, 0.07, 0.17)), fill="white", color="ink", width=0.8)
    c.polygon([(2.98, SHELF), (3.38, SHELF), (3.43, SHELF + 0.42), (2.93, SHELF + 0.42)], fill=tint("#2493B8", 0.70), color="ink", width=1.0, opacity=0.65)
    q = put(3.98, SHELF, 0.95)
    c.polygon(q([(-0.19, 0), (0.19, 0), (0.19, 0.44), (0.08, 0.54), (0.08, 0.60), (-0.08, 0.60), (-0.08, 0.54), (-0.19, 0.44)]), fill=tint("#8A5A2B", 0.35), color="ink", width=1.1)
    c.polygon(q(box(-0.11, 0.60, 0.11, 0.74)), fill=SOFT, color="ink", width=0.9)
    c.polygon(q(box(-0.19, 0.10, 0.19, 0.36)), fill="white", color="ink", width=0.7)
    for y in (0.29, 0.23, 0.17):
        c.path(q([(-0.13, y), (0.12, y)]), color="muted", width=0.8)
    # the lower shelf: the box, the strip that looks out, the leaflet
    y = Y0 + 0.09
    b = put(1.90, y)
    c.polygon(b(box(0, 0, 1.12, 0.46)), fill=SHADE, color="ink", width=1.1)
    c.polygon(b([(0, 0.46), (0.12, 0.60), (1.24, 0.60), (1.12, 0.46)]), fill="white", color="ink", width=1.0)
    c.polygon(b([(1.12, 0), (1.24, 0.14), (1.24, 0.60), (1.12, 0.46)]), fill=RED, color="ink", width=1.0)
    c.polygon(b(box(0.10, 0.12, 0.66, 0.24)), fill="accent", color=None)
    c.path(b([(0.10, 0.34), (0.90, 0.34)]), color="ink", width=1.0)
    strip(c, put(2.96, y + 0.02, 0.78, angle=0))
    # the leaflet hangs over the edge and shows its folds
    x0, x1 = 3.86, 4.36
    folds = [(y + 0.36, 0.0), (y + 0.02, 0.05), (y - 0.30, -0.03), (y - 0.62, 0.05), (y - 0.92, -0.02)]
    for i, ((ya, da), (yb, db)) in enumerate(zip(folds, folds[1:], strict=False)):
        c.polygon([(x0 + da, ya), (x1 + da, ya), (x1 + db, yb), (x0 + db, yb)], fill="white" if i % 2 == 0 else FAINT, color="ink", width=1.0)
        for t in (0.2, 0.4, 0.6, 0.8):
            yy, dd = ya + t * (yb - ya), da + t * (db - da)
            c.path([(x0 + dd + 0.06, yy), (x1 + dd - (0.07 if t != 0.6 else 0.20), yy)], color="muted", width=0.8)
    # the basin and the tap
    c.polygon(np.vstack([[(0.96, 0.58), (3.24, 0.58)], sh.spline([(3.24, 0.58), (3.12, 0.28), (2.82, 0.08), (2.70, -0.10)], 10), sh.spline([(1.50, -0.10), (1.38, 0.08), (1.08, 0.28), (0.96, 0.58)], 10)]), fill="white", color="ink", width=1.3)
    c.polygon([(2.10 + 1.14 * np.cos(t), 0.58 + 0.09 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 72, endpoint=False)], fill=PALE, color="ink", width=1.0)
    line(c, (2.10, 0.62), (2.10, 0.90), (2.14, 1.02), (2.30, 1.00), (2.34, 0.86), width=5.0)
    line(c, (2.10, 0.62), (2.10, 0.90), (2.14, 1.02), (2.30, 1.00), (2.34, 0.86), width=3.0, color="white")
    c.path([(1.96, 0.90), (2.10, 0.90)], color="ink", width=2.6)
