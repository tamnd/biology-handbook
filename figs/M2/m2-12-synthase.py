"""M2, Chapter 12, fig:m2-12-synthase. Pig fatty acid synthase, entry 2VZ8, to scale, with the path of the growing chain.

The trace joins the alpha carbons of data/M2/pig-synthase. The carrier part was not seen in the crystal: its circle has the
length of 23 angstroms and its arm the 18 angstroms that Brignole and co-workers give, and its place is only a sketch."""

import numpy as np
from _m2_12 import inch, sites, synthase
from bhb.figlib import figure

S = 0.0197  # inches for an angstrom
ORDER = [("MAT", "1"), ("KS", "2"), ("KR", "3"), ("DH", "4"), ("ER", "5")]


@figure(
    "m2-12-synthase",
    size=(5.3, 3.55),
    alt=(
        "Pig fatty acid synthase as a line through its two chains, one plum and one grey. Together they look like a broad cross:"
        " two arms below, two legs above, and a narrow waist between them. On the plum half five numbered discs mark the active"
        " sites, and arrows lead from 1 at the tip of the lower arm to 2 near the middle, up to 3, on to 4 and to 5 at the top,"
        " and back to 2. A dashed ball with a short arm hangs beside 3; it was not seen in the crystal. A bar shows five"
        " nanometres. A list names the five jobs."
    ))
def draw(c):
    inch(c)
    synthase(c, (0, 0), S, {"A": "protein", "B": "ink"}, width=1.7)
    at = {k[1]: S * v for k, v in sites().items() if k[0] == "A"}
    r = 0.095
    ways = [("MAT", "KS", 0.0), ("KS", "KR", 0.1), ("KR", "DH", -0.05), ("DH", "ER", 0.06), ("ER", "KS", -0.2)]
    for a, b, bow in ways:
        p, q = at[a], at[b]
        d = (q - p) / np.linalg.norm(q - p)
        n = np.array([-d[1], d[0]])
        t = np.linspace(0, 1, 20)[:, None]
        m = (p + q) / 2 + 2 * bow * n
        pts = (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q
        keep = (np.linalg.norm(pts - p, axis=1) > r + 0.01) & (np.linalg.norm(pts - q, axis=1) > r + 0.03)
        c.path(pts[keep], color="white", width=4.2, layer=5)
        c.path(pts[keep], color="accent", width=1.8, arrow="->", layer=6)
    for name, n in ORDER:
        c.circle(at[name], r, n=32, fill="accent", color="white", width=1.0, layer=7)
        c.label(at[name], n, pos="center", color="white")
    end = at["END"]
    ball = end + np.array([-0.5, -0.02])
    c.segment(end, ball + (0.23, 0.0), color="ink", width=1.0, dash="densely dashed", layer=6)
    c.circle(ball, 0.23, n=40, color="ink", width=1.1, dash="densely dashed", fill="white", layer=6)
    c.segment(ball + (-0.05, -0.22), ball + (-0.05, -0.22 - 18 * S), color="accent", width=1.8, layer=6)
    c.circle(ball + (-0.05, -0.22 - 18 * S), 0.04, n=16, fill="accent", color="accent", width=0.5, layer=7)
    x, y = 2.02, 2.1
    for k, words in enumerate(("loads two carbons", "joins", "gives electrons", "takes water out", "gives electrons")):
        c.circle((x, y - 0.25 * k), 0.08, n=24, fill="accent", color="accent", width=0.5)
        c.label((x, y - 0.25 * k), str(k + 1), pos="center", color="white")
        c.text((x + 0.11, y - 0.25 * k), words, pos="right")
    c.circle((x, 0.82), 0.085, n=24, color="ink", width=1.1, dash="densely dashed", fill="white")
    c.text((x + 0.11, 0.82), "carrier (a sketch)", pos="right")
    c.segment((x, 0.6), (x, 0.6 - 18 * S / 2), color="accent", width=1.8)
    c.circle((x, 0.6 - 18 * S / 2), 0.035, n=16, fill="accent", color="accent", width=0.5)
    c.text((x + 0.11, 0.52), "its arm", pos="right")
    x0 = 2.1
    c.segment((x0, -0.62), (x0 + 50 * S, -0.62), width=1.8)
    for x in (x0, x0 + 50 * S):
        c.segment((x, -0.66), (x, -0.58), width=1.0)
    c.label((x0 + 25 * S, -0.52), r"5\,\mathrm{nm}", pos="center")
