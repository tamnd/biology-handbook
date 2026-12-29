"""G2, Chapter 3, fig:g2-03-opening-plate. The ring of DNA of one cell of E. coli as tracks of silver grains, half
copied, with the cell at the same scale. The tracks follow the description of Cairns (1963); they are a drawing."""

import numpy as np
from _g2_03 import CODE, FAINT, inch, lead, lines, say  # noqa: F401
from bhb.figlib import BACK, figure

SCALE = 0.52  # inches for 100 micrometres
LONG = 1578.0  # the contour of 4,641,652 base pairs in micrometres


def wavy(pts, rng, size):
    """A smooth random walk added to a curve that stays put at its two ends."""
    n = len(pts)
    t = np.linspace(0, 1, n)
    out = np.array(pts, float)
    for k in range(2, 9):
        out += (size / k) * np.sin(np.pi * k * t)[:, None] * rng.normal(size=2)
    return out


def even(pts, step):
    """Points on a curve at one distance from one to the next."""
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    s = np.arange(0, d[-1], step)
    return np.stack([np.interp(s, d, pts[:, 0]), np.interp(s, d, pts[:, 1])], axis=1), d[-1]


@figure(
    "g2-03-opening-plate",
    size=(5.3, 3.45),
    alt=(
        "Rows of small dark grains on a pale film. They form one large closed loop. For about half of the way round, "
        "the single track is split into two tracks that leave each other at one place and meet again at another. A "
        "scale bar shows 100 micrometres. A bacterium at the same scale is a dot near the edge, and a lens shows it as "
        "a short rod 2 micrometres long."
    ))
def opening_plate(c):
    inch(c)
    rng = np.random.default_rng(11)
    c.rounded_rect(0, 0, 5.18, 3.32, 0.05, fill="#FBF7EE", color="muted", width=0.8, layer=BACK)
    t = np.radians(np.linspace(35, 215, 90))
    upper = np.stack([2.15 + 1.62 * np.cos(t), 1.62 + 1.38 * np.sin(t)], axis=1)
    p, q = upper[0], upper[-1]
    s = np.linspace(0, 1, 90)[:, None]
    chord = p + s * (q - p) + np.sin(np.pi * s) * np.array([0.42, -0.42])
    t = np.radians(np.linspace(215, 395, 90))
    lower = np.stack([2.15 + 1.62 * np.cos(t), 1.62 + 1.38 * np.sin(t)], axis=1)
    lower = p + (lower - p) * 1.0
    for k, (way, size) in enumerate(((upper, 0.12), (chord, 0.16), (lower, 0.12))):
        pts, _ = even(wavy(way, rng, size), 0.0135)
        pts = pts + rng.normal(scale=0.009, size=pts.shape)
        keep = rng.random(len(pts)) < 0.8
        for a, d in ((0, 0.017), (1, 0.022), (2, 0.013)):
            c.stipple(pts[keep][a::3], d, color="#2B2622")
    c.stipple(np.stack([rng.uniform(0.06, 5.1, 150), rng.uniform(0.06, 3.26, 150)], axis=1), 0.012, color="#8A8178")
    # the bar of the scale
    c.segment((4.3, 0.36), (4.3 + SCALE, 0.36), width=1.6)
    say(c, 4.3 + SCALE / 2, 0.19, "$100\\,$\\textmu m")
    # the cell at the same scale, and the lens
    dot = np.array([4.42, 1.12])
    c.segment(dot - (0.0052, 0), dot + (0.0052, 0), color="accent", width=0.75)
    c.circle(dot, 0.05, color="ink", width=0.6)
    eye = np.array([4.42, 1.98])
    c.circle(eye, 0.43, fill="white", color="ink", width=1.0)
    c.path([dot + (-0.035, 0.036), eye + (-0.2, -0.38)], width=0.5)
    c.path([dot + (0.035, 0.036), eye + (0.2, -0.38)], width=0.5)
    c.rounded_rect(eye[0] - 0.27, eye[1] - 0.12, eye[0] + 0.27, eye[1] + 0.12, 0.119, fill="#F3E2D6", color="accent", width=1.4)
    lines(c, (4.42, 2.68), "one cell,|same scale")
