"""L5, Chapter 8, fig:l5-08-white-sheet (06-a-white-sheet-at-night.md). A sheet, a lamp on a battery and the path of one moth that keeps its
back to the light."""

import numpy as np

from _l5_08 import CODE, GREY, MID, PALE, beetle, fly, lamp, lead, line, moon, moth, put, rect, ring_path, say, w, watcher  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
G = 0.52
NIGHT = tint("ink", 0.28)
FIELD = tint("ink", 0.45)


@figure("l5-08-white-sheet", size=(W, H), aspect="equal",
        alt="At night a white sheet hangs between two poles, its lower edge on the ground. A small lamp with a battery stands in front of it. On the sheet sit five moths, one beetle "
            "and one small fly. In red, the path of one moth makes two rings round the lamp and ends on the sheet. A person with a notebook stands at the side. Labels: sheet, lamp "
            "on a battery, path of a moth.")
def white_sheet(c):
    c.view(0, W, 0, H)
    rect(c, 0, 0, W, H, fill=NIGHT, color=None)
    rect(c, 0, 0, W, G + 0.12, fill=FIELD, color=None)
    moon(c, 4.80, 2.82, 0.17)
    rs = np.random.default_rng(5)
    for x, y in zip(rs.uniform(3.95, 5.2, 14), rs.uniform(1.95, 3.1, 14), strict=True):
        if abs(x - 4.85) > 0.3 or abs(y - 2.82) > 0.3:
            c.circle((x, y), 0.012, fill="white", color=None)
    x0, x1, y0, y1 = 0.34, 3.66, G - 0.04, 2.98
    for x in (x0 - 0.06, x1 + 0.06):
        c.segment((x, G - 0.10), (x, y1 + 0.12), color="white", width=5.2)
        c.segment((x, G - 0.10), (x, y1 + 0.12), color="ink", width=3.4)
    c.polygon([(x0, y1), (1.2, y1 - 0.045), (2.0, y1 - 0.06), (2.8, y1 - 0.045), (x1, y1), (x1, y0), (x1 + 0.02, y0 - 0.26), (x0 - 0.02, y0 - 0.26), (x0, y0)], fill="white", color="ink", width=1.1)
    c.path([(x0, y0), (x1, y0)], color="muted", width=0.7)
    for x, y, s, a, dark in ((0.66, 2.30, 0.36, 10, PALE), (1.02, 1.62, 0.30, -14, GREY), (3.28, 2.24, 0.34, 8, GREY), (0.70, 0.96, 0.30, 18, MID)):
        moth(c, put(x, y, s, a), 0.6, fill=dark)
    beetle(c, put(2.98, 1.72, 0.24, 24), 0.5)
    fly(c, put(1.16, 2.18, 0.17, -20), 0.4)
    # the lamp and the path
    lx, ly = 2.02, 0.36
    p = ring_path((1.36, 2.70), (lx, 1.02), 0.72, 0.52, (2.50, 2.03))
    c.path(p, color="accent", width=1.5)
    moth(c, put(2.58, 2.17, 0.32, -25), 0.6, fill="white")
    lamp(c, lx, ly, 1.35, 1.0)
    say(c, 1.44, 2.70, "path of a moth", pos="right", color="accent")
    say(c, 3.28, 2.70, "sheet")
    say(c, lx, 0.11, "lamp on a battery", color="white")
    watcher(c, 4.55, 0.30, 1.72, coat=PALE)
