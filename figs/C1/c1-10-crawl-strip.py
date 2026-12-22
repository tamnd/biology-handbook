"""C1, Chapter 10, fig:crawl-strip (05-how-a-cell-crawls.md). A cell crawls in four steps: grow the front, grip,
pull the body up, let go at the rear and reuse the beads. The panels match mech:crawl. Our own drawing, not to
scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import THREAD, bead, ground, smooth_arrow

CODE = "C1"

PANELS = 4            # one panel for each step of mech:crawl


def cell(c, back, front, sheet_to):
    """A crawling cell seen from the side: a mound on the ground, with a thin front sheet reaching to sheet_to."""
    xs = np.linspace(back, front, 40)
    mound = 4.2 * np.exp(-((xs - (back + front) / 2) / ((front - back) / 2.2)) ** 2)
    top = np.stack([xs, mound], axis=1)
    sheet = np.array([(front, 0.9), (sheet_to, 0.7), (sheet_to, 0.0)])
    outline = np.vstack([[(back, 0.0)], top, sheet])
    c.path(outline, color="ink", width=1.2, fill=tint("ink", 0.95), closed=True)


@figure("c1-10-crawl-strip", size=(5.3, 1.9), panels=4, cols=4,
        alt="Four panels of a crawling cell seen from the side, moving right. Panel 1: short actin filaments grow "
            "against the front membrane and push it out into a thin sheet. Panel 2: grips form under the new front and "
            "anchor to the ground. Panel 3: myosin motors pull the body forward towards the grips. Panel 4: at the "
            "rear the grips release and the actin is taken apart into beads that move forward. The whole cell has "
            "advanced one step.")
def crawl_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        ground(p, -1, 11, 0)
    # panel 1: grow actin at the front, pushing the membrane out
    cell(p1, 0, 6, 9)
    for y in (0.3, 0.6, 0.9):
        for x0 in (6.2, 7.0, 7.8):
            p1.segment((x0 - 0.6, y), (x0 + 0.3, y), color="accent", width=0.9)
    smooth_arrow(p1, (8.4, 0.5), (9.6, 0.5), color="accent", width=1.0)
    p1.caption = "grow at the front"
    # panel 2: grips anchor the new front to the ground
    cell(p2, 0, 6, 9)
    for x in (6.6, 7.6, 8.6):
        p2.segment((x, 0.6), (x, 0.0), color="accent", width=1.2)
        p2.segment((x - 0.3, 0.0), (x + 0.3, 0.0), color="accent", width=1.2)
    p2.caption = "grip the ground"
    # panel 3: myosin pulls the body forward towards the grips
    cell(p3, 0, 6, 9)
    for x in (6.6, 7.6, 8.6):
        p3.segment((x, 0.5), (x, 0.0), color=THREAD, width=1.0)
    bead(p3, (2.6, 1.6), 0.45, k=0.4)
    bead(p3, (3.2, 1.6), 0.45, k=0.4)
    smooth_arrow(p3, (2.0, 2.4), (5.0, 2.4), color="accent", width=1.4)
    p3.caption = "pull the body up"
    # panel 4: let go at the rear, break actin into beads that move forward; the cell has advanced one step
    cell(p4, 2, 8, 10)
    rng = np.random.default_rng(4)
    for _ in range(7):
        bead(p4, (rng.uniform(1.4, 3.0), rng.uniform(0.6, 2.4)), 0.35, k=0.45)
    smooth_arrow(p4, (2.6, 2.9), (7.0, 3.2), color=THREAD, width=0.9)
    smooth_arrow(p4, (1.5, -0.9), (4.5, -0.9), color="accent", width=1.2)
    p4.label((3.0, -0.9), "one step", pos="below", color="accent", math=False)
    p4.caption = "let go, reuse beads"
