"""M2, Chapter 4, fig:m2-04-one-kind. The cut of steps 4 and 5: one chain of six becomes two equal chains of three."""

import numpy as np
from _m2_04 import bond, chain, frame, inch, oxygen, phos
from bhb.figlib import figure

STEP, R = 0.31, 0.1


def side(c, ps, n, to=0.27):
    """The C=O of carbon n, to the right."""
    oxygen(c, ps[n], ps[n] + (to, 0), R)


def end(c, ps, n, d):
    """The phosphate at the end of a chain, above (d = 1) or below (d = -1)."""
    q = ps[n] + (0, d * 0.25)
    bond(c, ps[n], q)
    phos(c, q, 0.085)


def scissors(c, x, y):
    """Scissors that come from the left, with the tips at (x, y)."""
    for s in (1, -1):
        tip, ring = np.array([x, y + s * 0.045]), np.array([x - 0.42, y - s * 0.10])
        u = (ring - tip) / np.hypot(*(ring - tip))
        c.path([tip, ring - 0.055 * u], color="ink", width=1.4)
        c.circle(ring, 0.055, color="ink", width=1.3)


@figure("m2-04-one-kind", size=(5.29, 2.75), panels=4, alt="Four panels: a chain of six carbons with scissors in its"
        " middle, two chains of three, the upper one turned round, and two equal chains side by side.")
def draw(a, b, d, e):
    for c in (a, b, d, e):
        inch(c)
        frame(c, -0.6, -2.02, 0.6, 0.46)
    ps = chain(a, (0, 0), (1, 2, 3, 4, 5, 6), STEP, (0, -1), R)
    end(a, ps, 1, 1)
    end(a, ps, 6, -1)
    side(a, ps, 2)
    scissors(a, -0.06, -2.5 * STEP)
    gap = 0.11
    for c in (b, d):
        up = chain(c, (0, gap), (1, 2, 3) if c is b else (3, 2, 1), STEP, (0, -1), R)
        low = chain(c, (0, -3 * STEP - gap), (4, 5, 6), STEP, (0, -1), R)
        end(c, low, 6, -1)
        side(c, low, 4)
        if c is b:
            end(c, up, 1, 1)
            side(c, up, 2)
        else:
            end(c, up, 1, -1)
            side(c, up, 3)
            x, y = up[2] + (0.29, 0)
            c.label((x, y), r"\mathrm{O}", pos="center", color="muted")
            c.spline([(x + 0.09, y + 0.01), (x + 0.17, y + STEP / 2), (x + 0.07, y + STEP - 0.02)], color="muted",
                     width=0.9, arrow="->")
            c.spline([(-0.16, up[3][1] + 0.04), (-0.36, up[2][1]), (-0.17, up[1][1] - 0.02)], color="muted", width=0.9,
                     arrow="->")
    y = -1.5 * STEP
    for x, names in ((-0.3, (3, 2, 1)), (0.3, (4, 5, 6))):
        ps = chain(e, (x, y), names, STEP, (0, -1), R)
        n = names[0]
        oxygen(e, ps[n], ps[n] + (0, 0.27), R)
        end(e, ps, names[-1], -1)
        for k in range(3):
            if x < 0:
                e.path([(x + 0.16, y - k * STEP), (-x - 0.16, y - k * STEP)], color="muted", width=0.7, dash="dotted")
    a.caption, b.caption, d.caption, e.caption = "one chain", "the cut", "C=O moves", "one kind"
