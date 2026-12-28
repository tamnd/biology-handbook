"""C1, Chapter 5, fig:fusion-strip. The fusion experiment of Frye and Edidin 1970: a mouse cell and a human cell
joined into one, watched over time as their two sets of surface proteins mix.

The mouse protein carries the green label and the human protein the red label, as in the paper; the two also take
two dot shapes (a filled dot and an open ring) so the sign is never colour alone. The small plot below gives the
share of fully mixed cells against time. No rust accent here: this figure already carries the two series colours.

The mixing is drawn, not measured: a logistic boundary that sharpens to two clean halves at 0 min and flattens to a
full mix by 40 min, seeded so the picture is the same each time."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, HUMAN, MOUSE  # noqa: F401


def share(t):
    """The drawn share of fully mixed cells at time t minutes: an S-shaped rise."""
    return 1.0 / (1.0 + np.exp(-(t - 15.0) / 6.0))


def dots(c, centre, r, blur, rng):
    """Dots in a cell. Each keeps its label (mouse or human) but spreads from its start half as `blur` grows, so
    the sharp line of 0 min washes out to a full mix."""
    cx, cy = centre
    n = 38
    put = []
    while len(put) < n:
        x = rng.uniform(cx - r, cx + r)
        y = rng.uniform(cy - r, cy + r)
        if (x - cx) ** 2 + (y - cy) ** 2 > (r - 0.16) ** 2 or any(np.hypot(x - a, y - b) < 0.25 for a, b in put):
            continue
        if blur < 0.1 and abs(x - cx) < 0.16:      # at 0 min nothing lies on the line between the halves
            continue
        put.append((x, y))
        p_mouse = 1.0 / (1.0 + np.exp((x - cx) / max(blur, 1e-3)))
        if rng.random() < p_mouse:
            c.circle((x, y), 0.09, color=MOUSE, width=0.6, fill=MOUSE)        # mouse: a filled dot
        else:
            c.circle((x, y), 0.11, color=HUMAN, width=0.9)                    # human: an open ring


@figure("c1-05-fusion-strip", size=(FULL, 3.1),
        alt="A strip of four round cells left to right, marking time after fusion. First at 0 minutes: one cell, left "
            "half covered in green dots, right half in red dots, a sharp line between. Second at a few minutes: the "
            "line is blurred, some dots have crossed. Third around 20 minutes: green and red are spread more evenly. "
            "Fourth at 40 minutes: green and red dots are mixed evenly all over the cell. Below, a small plot shows "
            "the fraction of fully mixed cells rising with time toward over 0.9 by 40 minutes.")
def fusion_strip(c):
    assert share(40) > 0.9                       # over 90 percent mixed by 40 min at 37 degrees (frye1970)
    times = [0, 5, 20, 40]
    blurs = [0.02, 0.22, 0.7, 3.0]
    centres = [1.9, 5.0, 8.1, 11.2]
    cy, r = 5.4, 1.25
    rng = np.random.default_rng(7)
    for cx, t, blur in zip(centres, times, blurs):
        c.circle((cx, cy), r, color="ink", width=1.1)
        if t == 0:
            c.segment((cx, cy - r), (cx, cy + r), color="muted", width=0.8, dash="dashed")
        dots(c, (cx, cy), r, blur, rng)
        c.label((cx, cy - r - 0.15), f"{t} min", pos="below", math=False)

    # the key: the two labels and their two shapes
    c.circle((0.7, 7.3), 0.09, color=MOUSE, width=0.6, fill=MOUSE)
    c.label((0.95, 7.3), "mouse", pos="right", color=MOUSE, math=False, size="small")
    c.circle((3.2, 7.3), 0.11, color=HUMAN, width=0.9)
    c.label((3.45, 7.3), "human", pos="right", color=HUMAN, math=False, size="small")

    # the small plot below: share of fully mixed cells (0 to 1) against time (0 to 40 min)
    px0, px1, py0, py1 = 3.6, 9.4, 0.5, 2.9

    def px(t):
        return px0 + (px1 - px0) * t / 40.0

    def py(s):
        return py0 + (py1 - py0) * s

    c.segment((px0, py0), (px1, py0), color="ink", width=1.0)
    c.segment((px0, py0), (px0, py1), color="ink", width=1.0)
    for t in (0, 20, 40):
        c.tick((px(t), py0), direction=(0, -1))
        c.label((px(t), py0 - 0.05), str(t), pos="below", math=False, size="small")
    for s in (0.0, 0.5, 1.0):
        c.tick((px0, py(s)), direction=(-1, 0))
        c.label((px0 - 0.05, py(s)), f"{s:g}", pos="left", math=False, size="small")
    curve = [(px(t), py(share(t))) for t in np.linspace(0, 40, 60)]
    c.path(curve, color="ink", width=1.4)
    c.circle((px(40), py(share(40))), 0.08, color="ink", width=1.0, fill="ink")
    c.label((px(40), py(share(40)) + 0.12), "40 min", pos="above", math=False, size="small")
    c.label(((px0 + px1) / 2, py0 - 0.35), "time (min)", pos="below", math=False, size="small")
    c.label((px0 + 0.15, py1 + 0.18), "share mixed", pos="right", math=False, size="small")
