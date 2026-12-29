"""E4, Chapter 13, fig:e4-13-three-wings (03-a-wing-on-the-fourth-finger.md). Three right wings from above. Own shapes: the pterosaur after the bones described by
Witton and Habib 2010 and the skin described by Elgin and others 2011."""

import numpy as np

from _e4_13 import BONE, CLEAR, CODE, DIGIT, MANY, ONE, TWO, bone, curve, fill_of, lead, oval, say, sh, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
X = 0.62


def stub(c, y, low):
    """The right half of the body, cut off at the left."""
    c.polygon([(X - 0.42, y + 0.18), (X - 0.12, y + 0.16), (X, y + 0.03), (X, y - 0.2), (X - 0.1, low + 0.12), (X - 0.42, low)], fill=BONE, color="ink", width=0.7)


def chain(c, y, pts, wide, color, taper=0.85):
    for k, (p, q) in enumerate(zip(pts, pts[1:], strict=False)):
        bone(c, (X + p[0], y + p[1]), (X + q[0], y + q[1]), wide * taper ** k, color, width=0.5)


@figure("e4-13-three-wings", size=(W, H), aspect="equal",
        alt="Three right wings from above, one under the other: a pterosaur with one very long fourth finger and a wing of skin; a bird with a short hand and long feathers; a bat with four long fingers in a wing of skin. Bones of the same kind have the same colour.")
def wings(c):
    c.view(0, W, 0, H)
    # pterosaur
    y = 3.05
    at = lambda pts: [(X + a, y + b) for a, b in pts]  # noqa: E731, B023
    tip = [(1.5, 0.2), (2.42, 0.17), (3.2, 0.04), (3.85, -0.15), (4.42, -0.42)]
    skin = curve([(0, 0.05), (0.5, 0.12), (1.0, 0.26), (1.5, 0.27)], 6).tolist() + tip[1:] + curve([(4.42, -0.42), (3.4, -0.27), (2.2, -0.36), (1.1, -0.46), (0.42, -0.7)], 8).tolist() + [(0.0, -0.45)]
    c.polygon(at(skin), fill=CLEAR, color="ink", width=0.7)
    stub(c, y, y - 0.62)
    chain(c, y, [(-0.1, -0.4), (0.22, -0.5), (0.42, -0.7)], 0.05, "muted")
    chain(c, y, [(0.0, 0.0), (0.45, -0.1)], 0.1, ONE)
    chain(c, y, [(0.48, -0.06), (1.08, 0.2)], 0.055, TWO)
    chain(c, y, [(0.5, -0.12), (1.1, 0.14)], 0.055, TWO)
    chain(c, y, [(1.14, 0.18), (1.48, 0.2)], 0.075, MANY)
    for a, b in (((1.62, 0.33), (1.7, 0.4)), ((1.68, 0.29), (1.79, 0.33)), ((1.7, 0.25), (1.82, 0.25))):
        chain(c, y, [(1.5, 0.22), a, b], 0.032, DIGIT)
    chain(c, y, tip, 0.07, DIGIT)
    say(c, X + 1.0, y + 0.42, "pterosaur", pos="center")
    say(c, X + 2.75, y + 0.38, "fourth finger")
    lead(c, (X + 2.75, y + 0.27), (X + 2.7, y + 0.16))
    # bird
    y = 1.88
    stub(c, y, y - 0.5)
    for k, t in enumerate(np.linspace(0, 1, 9)):        # feathers on the lower arm
        root = np.array([X + 0.55 + 0.85 * t, y - 0.12 + 0.3 * t])
        end = root + np.array([0.12 + 0.35 * t, -0.52 - 0.06 * t])
        c.polygon(sh.tube(np.linspace(root, end, 12), np.interp(np.linspace(0, 1, 12), [0, 0.3, 0.8, 1], [0.05, 0.14, 0.15, 0.02])), fill=CLEAR, color="ink", width=0.5)
    for k, t in enumerate(np.linspace(0, 1, 9)):        # feathers on the hand
        root = np.array([X + 1.45 + 0.8 * t, y + 0.17 - 0.06 * t])
        end = np.array([X + 1.98 + 2.42 * t, y - 0.5 + 0.36 * t ** 1.6])
        c.polygon(sh.tube(np.linspace(root, end, 12), np.interp(np.linspace(0, 1, 12), [0, 0.3, 0.8, 1], [0.04, 0.12, 0.14, 0.02])), fill=CLEAR, color="ink", width=0.5)
    chain(c, y, [(0.0, 0.0), (0.55, -0.12)], 0.1, ONE)
    chain(c, y, [(0.58, -0.07), (1.38, 0.23)], 0.045, TWO)
    chain(c, y, [(0.6, -0.14), (1.42, 0.16)], 0.065, TWO)
    chain(c, y, [(1.46, 0.2), (1.98, 0.17)], 0.085, MANY)
    chain(c, y, [(1.5, 0.26), (1.72, 0.33)], 0.035, DIGIT)
    chain(c, y, [(2.02, 0.15), (2.24, 0.12), (2.4, 0.08)], 0.05, DIGIT)
    say(c, X + 0.85, y + 0.38, "bird")
    say(c, X + 3.2, y + 0.3, "feathers")
    lead(c, (X + 3.2, y + 0.18), (X + 3.12, y - 0.01))
    # bat
    y = 0.72
    ends = [(2.75, 0.27), (4.3, -0.28), (3.3, -0.56), (2.05, -0.62)]
    skin = curve([(0, 0.06), (0.6, 0.12), (1.3, 0.33)], 6).tolist() + [(1.5, 0.35), (2.1, 0.36), ends[0], (3.4, 0.16), ends[1]]
    for a, b, d in ((ends[1], ends[2], 0.14), (ends[2], ends[3], 0.14), (ends[3], (0.42, -0.62), 0.14)):
        skin += curve([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + d), b], 6).tolist()[1:]
    c.polygon(at(skin + [(0.0, -0.4)]), fill=CLEAR, color="ink", width=0.7)
    stub(c, y, y - 0.55)
    chain(c, y, [(-0.1, -0.36), (0.2, -0.42), (0.42, -0.62)], 0.045, "muted")
    chain(c, y, [(0.0, 0.0), (0.6, -0.14)], 0.09, ONE)
    chain(c, y, [(0.63, -0.1), (1.42, 0.28)], 0.06, TWO)
    chain(c, y, [(0.68, -0.13), (1.05, 0.04)], 0.03, TWO)
    chain(c, y, [(1.48, 0.32), (1.62, 0.44), (1.68, 0.5)], 0.035, DIGIT)
    for mid, more in (((2.2, 0.33), [ends[0]]), ((2.55, 0.26), [(3.4, 0.12), ends[1]]), ((2.45, 0.02), [(2.95, -0.24), ends[2]]), ((1.95, -0.08), [(2.05, -0.36), ends[3]])):
        chain(c, y, [(1.48, 0.27), mid], 0.045, MANY)
        chain(c, y, [mid, *more], 0.04, DIGIT)
    say(c, X + 0.85, y + 0.42, "bat")
    say(c, X + 3.35, y + 0.42, "fingers two to five")
