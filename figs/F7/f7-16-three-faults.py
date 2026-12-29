"""F7, Chapter 16, fig:f7-16-three-faults. Three drawn blots with made-up bands, each with one fault."""

from _f7_16 import CODE, PALE, band, head, inch, say, sheet  # noqa: F401
from bhb.figlib import figure


def lane_box(c, x0, y0, x1, y1):
    c.rounded_rect(x0, y0, x1, y1, 0.02, fill=PALE, color="ink", width=0.8)


@figure(
    "f7-16-three-faults",
    size=(5.32, 2.95),
    alt=(
        "Three drawn blots side by side, with made-up bands. (a) a splice: two halves with a thin pale line "
        "between them, where two pictures were joined. (b) a copy: two lanes with the same band, same shape "
        "and same speckles. (c) too much contrast: the grey background is gone and only hard black bands are left. "
        "A note says each is a drawing that shows the fault, not a photograph."
    ))
def three_faults(c):
    inch(c)
    import numpy as np
    w, h, top = 1.4, 1.2, 1.35
    x = [0.05, 1.72, 3.39]
    # (a) splice
    bx = x[0]
    lane_box(c, bx, top - h, bx + w, top)
    for k, s in enumerate((0.8, 0.85, 0.75, 0.9)):
        band(c, bx + 0.22 + 0.33 * k, top - 0.45, s, 0.26)
        band(c, bx + 0.22 + 0.33 * k, top - 0.85, 0.7, 0.26, color="muted")
    c.segment((bx + 0.72, top - h), (bx + 0.72, top), color="white", width=2.2)
    c.segment((bx + 0.72, top - h), (bx + 0.72, top), color="#BBBBBB", width=0.7, dash="dashed")
    head(c, bx + w / 2, top + 0.17, "(a) a splice")
    say(c, bx + w / 2, top - h - 0.17, "two pictures joined")
    # (b) a copy
    bx = x[1]
    lane_box(c, bx, top - h, bx + w, top)
    rng = np.random.default_rng(3)
    speck = rng.uniform(-0.04, 0.04, 5)
    for k in range(4):
        base = 0.8 if k not in (1, 3) else 0.86
        band(c, bx + 0.22 + 0.33 * k, top - 0.45, base, 0.26)
        band(c, bx + 0.22 + 0.33 * k, top - 0.85, 0.7, 0.26, color="muted")
    # mark the two identical lanes
    for k in (1, 3):
        c.rounded_rect(bx + 0.06 + 0.33 * k, top - 0.62, bx + 0.38 + 0.33 * k, top - 0.28, 0.02, fill=None, color="series2", width=1.2)
    c.path([(bx + 0.55, top - 0.28), (bx + 0.55, top - 0.14), (bx + 1.21, top - 0.14), (bx + 1.21, top - 0.28)],
           color="series2", width=1.1, arrow="->")
    head(c, bx + w / 2, top + 0.17, "(b) a copy")
    say(c, bx + w / 2, top - h - 0.17, "one band used twice")
    # (c) too much contrast
    bx = x[2]
    lane_box(c, bx, top - h, bx + w, top)
    for k, s in enumerate((1.0, 1.0, 1.0, 1.0)):
        c.rounded_rect(bx + 0.08 + 0.33 * k, top - 0.52, bx + 0.36 + 0.33 * k, top - 0.38, 0.0, fill="black", color=None)
        c.rounded_rect(bx + 0.08 + 0.33 * k, top - 0.92, bx + 0.36 + 0.33 * k, top - 0.78, 0.0, fill="black", color=None)
    head(c, bx + w / 2, top + 0.17, "(c) too much contrast")
    say(c, bx + w / 2, top - h - 0.17, "faint signal gone")
    say(c, 2.6, -0.55, "Each is a drawing that shows the fault, not a photograph.", pos="center")
