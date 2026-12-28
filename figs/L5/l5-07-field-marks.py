"""L5, Chapter 7, fig:l5-07-field-marks (02-field-marks.md). Two birds in five dresses: a European robin, adult and young,
and an Oriental magpie-robin, male, female and against the sky. Marks after the RSPB and the Bird Society of Singapore.
Our own drawing, the two species not at one scale."""

import numpy as np

from _l5_07 import DARK, GREY, RED, SOFT, WOOD, lines, oval, put, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 1.95
BLACK = tint("ink", 0.08)


def robin(c, x, y, s, young=False):
    b = put(c, "robin", x, y, s)
    back = tint(WOOD, 0.35)
    b.body(back)
    if young:
        b.patch((0.30, 0.20), (0.16, 0.12), (0.0, 0.0), (-0.10, -0.12), (0.10, -0.16), (0.30, -0.02), (0.38, 0.14), fill=tint(WOOD, 0.72))
        rng = np.random.default_rng(7)
        for u, v in np.stack([rng.uniform(0.02, 0.36, 90), rng.uniform(-0.10, 0.46, 90)], axis=1):
            e = b.r([(u, v)])[0]
            if sh.inside(b.q(b.p["body"]), [e])[0] and np.hypot(u - 0.285, v - 0.37) > 0.05:
                c.polygon(oval(*e, 0.011 * s, n=12), fill=tint(WOOD, 0.85) if u < 0.20 and v > 0.12 else DARK, color=None)
    else:
        b.patch((0.05, 0.02), (-0.14, -0.04), (-0.12, -0.18), (0.10, -0.18), (0.30, -0.02), (0.18, 0.06), fill="white")
        b.patch((0.42, 0.36), (0.33, 0.45), (0.25, 0.42), (0.21, 0.31), (0.15, 0.20), (0.15, 0.06), (0.26, 0.0), (0.40, 0.12), fill=RED)
    b.patch((0.09, 0.25), (0.0, 0.20), (-0.13, 0.06), (-0.27, -0.09), (-0.10, -0.05), (0.05, 0.03), (0.13, 0.14), fill=tint(WOOD, 0.1), color="ink", width=0.5)
    b.eye(0.024)
    c.path(b.q(b.p["body"]), closed=True, color="ink", width=0.8)


def dayal(c, x, y, s, dark, white="white"):
    b = put(c, "magpie-robin", x, y, s)
    b.body(dark)
    if white:
        b.patch((0.02, 0.02), (-0.14, -0.02), (-0.16, -0.12), (0.06, -0.12), (0.22, 0.06), (0.14, 0.09), fill=white)
        b.patch((0.11, 0.22), (0.05, 0.19), (-0.06, 0.08), (-0.18, 0.0), (-0.08, 0.04), (0.06, 0.12), fill=white)
        b.stroke((-0.22, 0.0), (-0.36, 0.09), (-0.50, 0.185), color=white, width=1.6)
        b.eye(0.018, fill="ink", ring="white")
    c.path(b.q(b.p["body"]), closed=True, color="ink", width=0.8)


@figure("l5-07-field-marks", size=(W, H), aspect="equal",
        alt="Five birds in a row. 1, an adult robin with a red face and breast. 2, a young robin of the same shape, brown"
            " with spots and no red. 3, a male magpie-robin, black above, with a white belly and a white stripe on the wing."
            " 4, a female with the same white stripe, grey in place of black. 5, a magpie-robin against the sky, all black:"
            " only the shape and the raised tail are left.")
def field_marks(c):
    c.view(0, W, 0, H)
    y = 0.78
    xs = [0.52, 1.56, 2.68, 3.72, 4.76]
    for x in xs:
        c.segment((x - 0.42, y), (x + 0.42, y), color="muted", width=0.8)
    robin(c, xs[0], y, 1.08)
    robin(c, xs[1], y, 1.08, young=True)
    dayal(c, xs[2] + 0.04, y, 1.16, BLACK)
    dayal(c, xs[3] + 0.04, y, 1.16, tint("ink", 0.45))
    put(c, "magpie-robin", xs[4] + 0.04, y, 1.16).shadow(BLACK)
    for x, words in zip(xs, (["robin,", "adult"], ["robin,", "young"], ["magpie-robin,", "male"], ["magpie-robin,", "female"], ["the same,", "against the sky"])):
        lines(c, x, y - 0.2, words)
    c.segment((2.12, 0.35), (2.12, 1.8), color="light", width=0.8)
    lines(c, 1.04, H - 0.12, ["the mark goes, the shape stays"], color="accent")
    lines(c, 3.7, H - 0.12, ["the stripe stays, then the light takes it"], color="accent")
