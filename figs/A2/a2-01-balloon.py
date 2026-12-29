"""A2, Chapter 1, fig:a2-01-balloon (Section 4). A fist in a soft balloon, and the bag of the belly in a slice."""

import numpy as np

from _a2_01 import GREY, closed, head, lead, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 2.75


@figure("a2-01-balloon", size=(W, H), aspect="equal", alt="Left: a fist pushes into a soft balloon from above, so one layer lies on the fist, the other layer lies outside, and a thin space is between them. Right: a slice of the belly with the bag as a thick line that goes round the liver and the bowel and in front of the kidneys and the spine.")
def balloon(c):
    c.view(0, W, 0, H)
    head(c, 1.28, H - 0.12, "a fist in a balloon")
    x, y = 0.98, 1.05
    fist = closed([(-0.17, 1.30), (-0.17, 0.72), (-0.42, 0.52), (-0.50, 0.12), (-0.34, -0.28), (0.02, -0.38), (0.36, -0.28), (0.50, 0.10), (0.42, 0.50), (0.17, 0.72), (0.17, 1.30)])
    fist = np.array([p for p in fist if p[1] < 1.22]) + [x, y]
    c.polygon(fist, fill=GREY, color="ink", width=0.8)
    a = np.radians(np.linspace(107, 433, 90))
    outer = np.stack([x + 0.80 * np.cos(a), y + 0.05 + 0.80 * np.sin(a)], axis=1)
    inner = closed([(0.24, 0.76), (0.48, 0.55), (0.57, 0.10), (0.41, -0.34), (0.02, -0.46), (-0.39, -0.34), (-0.57, 0.12), (-0.48, 0.56), (-0.24, 0.76)])
    inner = np.array([p for p in inner if not (abs(p[0]) < 0.235 and p[1] > 0.5)]) + [x, y]
    k = int(np.argmax(np.hypot(*(np.roll(inner, -1, axis=0) - inner).T)))
    inner = np.roll(inner, -k - 1, axis=0)
    if inner[0][0] < x:
        inner = inner[::-1]
    ring = np.vstack([outer, inner])
    c.path(ring, color="accent", width=2.0, closed=True)
    say(c, 2.02, 2.05, "fist", pos="right")
    lead(c, (1.99, 2.05), (x + 0.10, 1.98))
    say(c, 2.02, 1.52, "inner layer", pos="right")
    lead(c, (1.99, 1.52), (x + 0.53, 1.42))
    say(c, 2.02, 1.12, "thin space", pos="right")
    lead(c, (1.99, 1.12), (x + 0.67, 1.10))
    say(c, 2.02, 0.62, "outer layer", pos="right")
    lead(c, (1.99, 0.62), (x + 0.69, 0.68))
    m = 4.12
    head(c, m, H - 0.12, "the bag of the belly")
    b = Body(c, view="cut", at=(m, 1.22), s=2.20 / 292, about=(0, 26))
    b.draw("cut-belly/body", fill=TONE["skin"], width=1.0)
    b.draw("cut-belly/muscle", fill=TONE["meat"], color=None)
    b.draw("cut-belly/ribs", "cut-belly/vertebra", fill=TONE["bone"], width=0.5)
    b.draw("cut-belly/kidney-right", "cut-belly/kidney-left", fill=TONE["filter"], width=0.6)
    b.draw("cut-belly/aorta", fill=TONE["blood"], width=0.5)
    b.draw("cut-belly/inferior-vena-cava", fill=TONE["return"], width=0.5)
    b.draw("cut-belly/liver", fill=TONE["liver"], width=0.5)
    b.draw("cut-belly/transverse-colon", "cut-belly/ascending-colon", "cut-belly/descending-colon", "cut-belly/duodenum", "cut-belly/pancreas", fill=TONE["gut"], width=0.5)
    bag = [(-117, 14), (-114, 52), (-88, 92), (-45, 111), (0, 108), (45, 111), (88, 94), (113, 64), (103, 57), (82, 45), (56, 42), (36, 48), (24, 66), (4, 73), (-24, 71), (-46, 57), (-62, 47), (-84, 66), (-93, 58), (-88, 30), (-94, 4), (-106, -2)]
    c.path([b.p(*p) for p in closed(bag)], color="accent", width=2.0, closed=True)
    say(c, 3.02, 2.32, "liver", pos="right")
    lead(c, (3.20, 2.23), b.p(-101, 48))
    say(c, 3.02, 0.17, "kidney", pos="right")
    lead(c, (3.30, 0.27), b.p(-58, 2))
    say(c, m, 2.32, "front")
    say(c, m, 0.17, "back")
