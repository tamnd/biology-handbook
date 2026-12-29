"""A2, Chapter 13, fig:a2-13-chapter-map (index.md). The organs of digestion in the trunk, seen from the front, from the shared outlines of the body. The numbers are the sections."""

import numpy as np

from _a2_13 import lead, say, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure, tint

W, H = w(1), 3.6
LOW, HIGH = 828, 1492        # the part of the body that the picture shows, in mm above the ground
S = (H - 0.04) / (HIGH - LOW)
MID = 2.62


def band(ring, low, high):
    """The part of a ring between two heights."""
    for lim, sign in ((low, 1), (high, -1)):
        out = []
        for p, q in zip(ring, np.roll(ring, -1, axis=0)):
            a, b = sign * (p[1] - lim), sign * (q[1] - lim)
            if a >= 0:
                out.append(p)
            if (a >= 0) != (b >= 0):
                out.append(p + (q - p) * a / (a - b))
        ring = np.array(out)
    return ring


def number(c, x, y, n):
    c.circle((x, y), 0.125, fill="accent", color="ink", width=0.8)
    c.text((x, y), r"\textbf{" + str(n) + "}", pos="center", color="white")


@figure("a2-13-chapter-map", size=(W, H), aspect="equal",
        alt="The trunk of a body from the front, with the organs of digestion in place: the food pipe behind the breastbone, the stomach on the left side of the body, "
            "the liver on its right side, the pancreas behind the stomach, the small intestine in the middle, and the large intestine as a frame round it. Numbers in "
            "circles stand beside the organs: 1 and 2 with 4 at the stomach, 3 at the food pipe, 5 at the small intestine, 6 at the liver, 7 at the large intestine.")
def chapter_map(c):
    c.view(0, W, 0, H)
    b = Body(c, view="front", at=(MID, 0.02), s=S, about=(0, LOW))
    for shape in outlines("surface/skin"):
        ring = band(shape[0], LOW, HIGH)
        ring = ring[np.abs(ring[:, 0]) < 400]
        c.shapes([np.array([b.p(*p) for p in ring])], fill=TONE["skin"], color=None)
    b.draw("skeleton/ribs", "skeleton/sternum", fill=TONE["bone"], color=tint("ink", 0.62), width=0.4)
    b.draw("chest/oesophagus", "belly/duodenum", fill=TONE["gut"], width=0.9)
    b.draw("belly/small-intestine-loops", fill=tint("rna", 0.86), width=0.6)
    b.draw("belly/rectum", "belly/ascending-colon", "belly/descending-colon", "belly/transverse-colon", fill=TONE["gut"], width=0.9)
    b.draw("belly/pancreas", fill=tint("signal", 0.70), width=0.9)
    b.draw("belly/stomach", fill=tint("rna", 0.62), width=1.0)
    b.draw("belly/gall-bladder", "belly/liver", fill=TONE["liver"], width=1.0)
    # labels at both sides, with thin lines to the organs
    left, right = 1.02, 4.22
    rows = (("food pipe", right, 1405, (8, 1405), (3,)), ("stomach", right, 1225, (84, 1200), (1, 2, 4)), ("large intestine", right, 960, (100, 985), (7,)),
            ("liver", left, 1225, (-78, 1190), (6,)), ("pancreas", left, 1110, (-36, 1102), ()), ("small intestine", left, 960, (-30, 992), (5,)))
    for word, x, v, to, ns in rows:
        y = b.p(0, v)[1]
        pos = "right" if x > MID else "left"
        say(c, x, y, word, pos=pos)
        lead(c, (x - 0.02 if x > MID else x + 0.02, y), b.p(*to))
        for k, n in enumerate(ns):
            number(c, (x + 0.20 + 0.30 * k) if x > MID else (x - 0.20 - 0.30 * k), y - 0.27, n)
