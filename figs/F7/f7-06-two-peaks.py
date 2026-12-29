"""F7, Chapter 6, fig:f7-06-two-peaks. Distance against width: the two measures on a chromatogram, and three values of the resolution."""

import numpy as np
from _f7_06 import BLUE, CODE, RED, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.45


def hill(x, m, s):
    return np.exp(-0.5 * ((x - m) / s) ** 2)


@figure(
    "f7-06-two-peaks",
    size=(W, H),
    alt=(
        "Above, two bell curves of equal height that overlap, one solid and one dashed. An arrow with two heads between the tops shows the distance. Under each peak a bar shows its width at the base, between two straight lines that follow the sides. "
        "Below, three small pictures of two equal peaks: resolution 0.5, one broad hill with 16 percent of each on the wrong side; resolution 1.0, two hills with a valley and 2.3 percent; resolution 1.5, two hills with a flat floor between them and 0.13 percent."
    ))
def two(c):
    inch(c, W, H)
    y0, s, h = 1.95, 0.42, 1.0
    m1, m2 = 1.85, 1.85 + 4 * s * 1.0 + 0.0
    xs = np.linspace(0.4, 4.9, 400)
    c.segment((0.4, y0), (4.9, y0), width=0.8)
    for m, col, dash in ((m1, BLUE, "solid"), (m2, RED, "dashed")):
        ok = np.abs(xs - m) < 3.3 * s
        c.path([(x, y0 + h * hill(x, m, s)) for x in xs[ok]], color=col, width=1.7, dash=dash)
        # tangents at the steepest points meet the base at 2 s from the middle
        for q in (-1, 1):
            a = m + 2 * s * q
            c.segment((a, y0), (m + 0.55 * s * q, y0 + h * 0.6065 * 1.45), color="mutedtext", width=0.6)
        c.path([(m - 2 * s + 0.02, y0 - 0.09), (m + 2 * s - 0.02, y0 - 0.09)], color=col, width=1.1, arrow="<->")
        c.path([(m, y0 + h + 0.03), (m, y0 + h + 0.2)], color="mutedtext", width=0.6)
    say(c, m1, y0 - 0.25, "width")
    say(c, m2, y0 - 0.25, "width")
    c.path([(m1, y0 + h + 0.13), (m2, y0 + h + 0.13)], width=1.0, arrow="<->")
    say(c, (m1 + m2) / 2, y0 + h + 0.28, "distance")
    for k, (rs, lost) in enumerate(((0.5, "16"), (1.0, "2.3"), (1.5, "0.13"))):
        x0, yy, w, hh = 0.95 + 1.72 * k, 0.55, 0.135, 0.68
        d = 4 * w * rs
        a, b = x0 - d / 2, x0 + d / 2
        u = np.linspace(x0 - 0.8, x0 + 0.8, 260)
        left, right = hill(u, a, w), hill(u, b, w)
        c.segment((x0 - 0.8, yy), (x0 + 0.8, yy), width=0.8)
        for m, col, side in ((left, BLUE, u >= x0), (right, RED, u <= x0)):
            z = u[side]
            c.polygon([(z[0], yy), *[(p, yy + hh * v) for p, v in zip(z, m[side], strict=True)], (z[-1], yy)], fill=tint(col, 0.55), color=None, layer=BACK)
        c.path([(p, yy + hh * v) for p, v in zip(u, left, strict=True)], color=BLUE, width=1.0)
        c.path([(p, yy + hh * v) for p, v in zip(u, right, strict=True)], color=RED, width=1.0, dash="dashed")
        c.path([(p, yy + hh * v) for p, v in zip(u, left + right, strict=True)], width=1.4)
        c.path([(x0, yy), (x0, yy + hh * 1.15)], color="mutedtext", width=0.6, dash="dotted")
        c.label((x0, yy - 0.16), rf"R_\mathrm{{s}} = {rs}", pos="center")
        say(c, x0, yy - 0.39, lost + r"\,\%")
