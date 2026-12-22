"""C1, Chapter 7, fig:chapter-map (index.md). The path through the chapter: the evidence first, then the three facts of
the nucleus, which meet in the question of how one book is read many ways, and the lab below. A map, not to scale."""

import numpy as np

from bhb.figlib import figure

from _c1_07 import READ

CODE = "C1"

# Each box: centre (x, y), its lines of text, its section number. Two short lines keep the boxes narrow so the
# fixed-size labels sit inside them.
BOXES = {
    "cells": ((0.0, 5.0), ("two cells,", "one book"), 1),
    "envelope": ((6.0, 8.4), ("the envelope", "and its gates"), 2),
    "metres": ((6.0, 5.0), ("two metres", "in a box"), 3),
    "beads": ((6.0, 1.6), ("beads, fibres", "and chromosomes"), 4),
    "pages": ((12.4, 5.0), ("the same book,", "different pages"), 5),
    "stops": ((18.4, 5.0), ("where the", "picture stops"), 6),
    "lab": ((6.0, -1.8), ("the lab",), 7),
}
HH = 1.25


def hw(key):
    longest = max(len(line) for line in BOXES[key][1])
    return 0.135 * longest + 0.55


def edge(key, towards):
    (cx, cy), *_ = BOXES[key]
    d = np.array([towards[0] - cx, towards[1] - cy], float)
    if not d.any():
        return cx, cy
    s = min(hw(key) / abs(d[0]) if d[0] else np.inf, HH / abs(d[1]) if d[1] else np.inf)
    return cx + d[0] * s, cy + d[1] * s


@figure("c1-07-chapter-map", size=(4.77, 3.2),
        alt="A path with six stops. Two cells with one book stands alone on the left and splits into three middle "
            "stops, the envelope and its gates, two metres in a box, and beads, fibres and chromosomes. The three join "
            "at the same book read in different ways, and the last stop asks where the picture stops. The lab hangs "
            "below the middle stops.")
def chapter_map(c):
    for key, ((cx, cy), lines, number) in BOXES.items():
        accent = key == "pages"
        col = READ if accent else "ink"
        w = hw(key)
        c.rounded_rect(cx - w, cy - HH, cx + w, cy + HH, 0.3, color=col, width=1.3 if accent else 0.9)
        top = cy + HH - 0.45
        for i, line in enumerate(lines):
            c.text((cx, top - 0.52 * i), line, pos="center", color=col, size="footnotesize")
        c.label((cx - w + 0.1, cy + HH - 0.1), str(number), pos="above right", color=READ, size="footnotesize")
        icon(c, key, (cx, cy - HH + 0.55))

    def arrow(a, b, **kw):
        c.arrow(edge(a, BOXES[b][0]), edge(b, BOXES[a][0]), **kw)

    for mid in ("envelope", "metres", "beads"):
        arrow("cells", mid)
        arrow(mid, "pages")
    arrow("pages", "stops")
    # The lab hangs below the three middle stops.
    c.path([edge("beads", BOXES["lab"][0]), (6.0, -0.55)], color="muted", dash="dashed", arrow="->")

    c.label((0.0, 8.9), r"\itshape not to scale", pos="center", math=False, color="muted")


def icon(c, key, p):
    """One small sign in each box."""
    x, y = p
    if key == "cells":
        c.circle((x - 0.45, y), 0.26, color="ink", width=0.8)
        c.circle((x + 0.45, y), 0.26, color="ink", width=0.8)
    elif key == "envelope":
        c.arc((x, y), 0.4, 200, 340, color="ink", width=0.8)
        c.arc((x, y - 0.12), 0.4, 200, 340, color="ink", width=0.8)
    elif key == "metres":
        c.segment((x - 0.5, y), (x + 0.5, y), color="ink", width=0.8)
        for tx in (-0.5, -0.17, 0.17, 0.5):
            c.segment((x + tx, y), (x + tx, y + 0.18), color="ink", width=0.6)
    elif key == "beads":
        for dx in (-0.5, 0.0, 0.5):
            c.circle((x + dx, y), 0.18, color="ink", width=0.8)
    elif key == "pages":
        c.rounded_rect(x - 0.4, y - 0.28, x + 0.4, y + 0.28, 0.06, color=READ, width=0.8)
        c.segment((x, y - 0.28), (x, y + 0.28), color=READ, width=0.7)
    elif key == "stops":
        c.circle((x - 0.1, y + 0.05), 0.26, color="ink", width=0.8)
        c.segment((x + 0.09, y - 0.14), (x + 0.45, y - 0.4), color="ink", width=0.9)
    elif key == "lab":
        c.polyline([(x - 0.28, y + 0.3), (x - 0.28, y - 0.05), (x - 0.5, y - 0.35),
                    (x + 0.5, y - 0.35), (x + 0.28, y - 0.05), (x + 0.28, y + 0.3)], color="ink", width=0.8)
