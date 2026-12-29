"""Where the glands lie in the body, and the mass of each as a square."""

import math

import numpy as np
from _a2_08 import FAINT, ROSE, head, lead, line, oval, say
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure

W, H = 5.29, 3.5
CUT = 735                 # mm above the ground: the picture ends here
GRAM = 0.0036             # square inches for one gram
ISLETS = 0.045            # the share of the islets in the pancreas, as in Section 2


def skin(c, b):
    """The skin above the cut, with no line along the cut."""
    ring = outlines("surface/skin")[0][0]
    k = int(np.argmin(ring[:, 1]))
    ring = np.roll(ring, -k, axis=0)
    full = []
    for p, q in zip(ring, np.roll(ring, -1, axis=0)):
        if p[1] >= CUT:
            full.append(p)
        if (p[1] - CUT) * (q[1] - CUT) < 0:
            full.append(p + (CUT - p[1]) / (q[1] - p[1]) * (q - p))
    c.shapes([np.array([b.p(*p) for p in full])], fill=TONE["skin"], color=None, spline=False)
    run = []
    for p in full:
        run.append(b.p(*p))
        if abs(p[1] - CUT) < 1e-6 and len(run) > 1:
            line(c, *run, color="ink", width=0.9)
            run = []


def disc(c, x, y, n):
    c.circle((x, y), 0.095, fill="ink", color=None, n=32)
    c.text((x, y), str(n), color="white", size="footnotesize")


def square(c, x, y, grams, words):
    s = math.sqrt(grams * GRAM)
    c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], fill=ROSE if s > 0.1 else "ink", color="ink", width=0.8)
    if s < 0.5:
        say(c, x + s / 2 + 0.05, y, words, pos="right")
    else:
        say(c, x, y + 0.04, words)
    return s


@figure("a2-08-gland-map", size=(W, H), aspect="equal", alt="Left: a body from the front with six numbered glands in place. Right: squares whose area stands for the mass of each gland, for the reference woman and the reference man.")
def gland_map(c):
    c.view(0, W, 0, H)
    b = Body(c, at=(1.15, 0.06), s=3.36 / (1719 - CUT), about=(0, CUT))
    skin(c, b)
    b.draw("nerves/brain", "urinary/kidney", fill=FAINT, color="muted", width=0.5)
    b.draw("throat/thyroid-gland", "urinary/adrenal-gland", "belly/pancreas", "nerves/pituitary", fill=ROSE, width=0.7)
    for u in (-48, 48):
        c.polygon(oval(*b.p(u, 925), 0.055, 0.034), fill="white", color="ink", width=0.8)
    for u in (-16, 16):
        c.polygon(oval(*b.p(u, 782), 0.042, 0.062), fill="white", color="ink", width=0.8)
    for n, tip, to in ((1, (6, 1607), (130, 1607)), (2, (18, 1462), (112, 1500)), (3, (62, 1170), (122, 1210)), (4, (38, 1124), (122, 1092)), (5, (64, 925), (112, 925)), (6, (27, 782), (88, 782))):
        lead(c, b.p(*tip), b.p(*to))
        disc(c, *b.p(*to), n)

    # the masses
    a, m = 3.80, 4.74
    head(c, a, 3.36, "woman")
    head(c, m, 3.36, "man")
    rows = ((1, "pituitary", 3.08, 0.6, 0.6), (2, "thyroid", 2.76, 17, 20), (3, "adrenals", 2.40, 13, 14), (4, "pancreas", 1.80, 120, 140), (5, "ovaries", 1.08, 11, None), (6, "testes", 0.70, None, 35))
    for n, name, y, f, g in rows:
        disc(c, 2.46, y, n)
        say(c, 2.58, y, name, pos="right")
        for x0, grams in ((a, f), (m, g)):
            if grams is None:
                continue
            s = square(c, x0, y, grams, f"{grams}~g")
            if n == 4:
                t = s * math.sqrt(ISLETS)
                x1, y1 = x0 - s / 2, y - s / 2
                c.polygon([(x1, y1), (x1 + t, y1), (x1 + t, y1 + t), (x1, y1 + t)], fill="ink", color=None)
                if x0 == m:
                    lead(c, (x1 + t / 2, y1), (x1 + t / 2, y1 - 0.10))
                    say(c, x1 + t / 2, y1 - 0.19, "the islets", pos="center")
    say(c, 3.86, 0.24, "area of a square = mass")
