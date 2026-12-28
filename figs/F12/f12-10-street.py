"""F12, Chapter 10, fig:f12-10-street (02-the-dogs-street.md). One street for a person and, with a colour model, for a dog.

The colours of the right side come from the model of Vienot, Brettel and Mollon (1999) for an eye without the middle kind of cone: linear
red, green and blue become the answers of three kinds of cones, the missing one is worked out from the other two, and the way is gone back.
"""

import numpy as np

from _f12_10 import closed, head, line, oval, shoe, tint, w
from bhb.figlib import figure

W, H = w(1), 3.02
PW, PH = 2.56, 2.66
TO_CONES = np.array([[17.8824, 43.5161, 4.11935], [3.45565, 27.1554, 3.86714], [0.0299566, 0.184309, 1.46709]])
FILL_IN = np.array([[1, 0, 0], [0.494207, 0, 1.24827], [0, 0, 1]])


def two_cones(colour):
    v = np.array([int(colour[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    lin = np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    lin = np.clip(np.linalg.inv(TO_CONES) @ FILL_IN @ TO_CONES @ lin, 0, 1)
    v = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * a):02X}" for a in v)


def scene(c, x0, dog):
    k = two_cones if dog else (lambda a: a)
    edge = None if dog else "ink"

    def area(pts, colour, width=0.8, line_=True):
        c.polygon([(x0 + a, b) for a, b in pts], fill=k(colour), color=edge if line_ else None, width=width)

    area([(0, 1.18), (PW, 1.18), (PW, PH), (0, PH)], "#CFE6F2", line_=False)
    area([(0, 0.62), (PW, 0.62), (PW, 1.18), (0, 1.18)], "#6FAE4E", line_=False)
    area([(0, 0), (PW, 0), (PW, 0.62), (0, 0.62)], "#CDC8BF", line_=False)
    if not dog:
        for u in (0.52, 1.10, 1.68, 2.26):
            c.path([(x0 + u, 0.62), (x0 + u - 0.12, 0)], color=tint("ink", 0.55), width=0.6)
        for u, v in ((0.16, 1.02), (0.60, 0.80), (1.06, 0.98), (1.34, 0.74), (2.42, 0.84), (2.30, 1.06), (0.30, 0.74)):
            for m in (-0.03, 0.0, 0.03):
                c.path([(x0 + u, v - 0.03), (x0 + u + m, v + 0.05)], color="#3F7A2A", width=0.7)
    # the house
    area([(0.12, 1.14), (1.08, 1.14), (1.08, 1.80), (0.12, 1.80)], "#F1E6CF")
    area([(0.02, 1.78), (0.60, 2.30), (1.18, 1.78)], "#C8452F")
    area([(0.50, 1.14), (0.72, 1.14), (0.72, 1.56), (0.50, 1.56)], "#7A5230")
    for u in (0.20, 0.80):
        area([(u, 1.34), (u + 0.20, 1.34), (u + 0.20, 1.60), (u, 1.60)], "#8FB4C8")
        if not dog:
            c.path([(x0 + u + 0.10, 1.34), (x0 + u + 0.10, 1.60)], width=0.6)
            c.path([(x0 + u, 1.47), (x0 + u + 0.20, 1.47)], width=0.6)
    # the tree
    area([(1.60, 1.06), (1.74, 1.06), (1.71, 1.66), (1.63, 1.66)], "#7A5230")
    area(closed((1.28, 1.72), (1.34, 2.10), (1.66, 2.36), (2.00, 2.12), (2.06, 1.74), (1.68, 1.56)), "#3E8A3A")
    if not dog:
        for u, v in ((1.48, 1.86), (1.70, 2.06), (1.84, 1.82), (1.60, 1.70), (1.52, 2.06)):
            line(c, (x0 + u - 0.06, v), (x0 + u, v + 0.05), (x0 + u + 0.06, v), color="#24601F", width=0.8)
    # the lamp post
    area([(2.24, 0.52), (2.30, 0.52), (2.30, 2.18), (2.24, 2.18)], "#4A4A50")
    area([(2.15, 2.18), (2.39, 2.18), (2.34, 2.42), (2.20, 2.42)], "#F6E7A0")
    # the balls
    for u, v, colour in ((0.86, 0.88, "#D8281E"), (1.36, 0.94, "#2459C9")):
        area([(a, b) for a, b in oval(u, v, 0.095, 0.095, 30)], colour)
    # the smell
    if dog:
        for i in range(9):
            shoe(c, x0 + 0.20 + 0.225 * i, 0.24 + (0.06 if i % 2 else -0.06), 0.24, -84, tint("ink", 0.80 - 0.075 * i), left=bool(i % 2))
        for a, b, d in ((0.24, 0.13, 0.62), (0.16, 0.09, 0.42), (0.09, 0.05, 0.22)):
            c.polygon([(x0 + p, q) for p, q in oval(2.27, 0.60, a, b, 40)], fill=tint("ink", d), color=None)
        area([(2.24, 0.60), (2.30, 0.60), (2.30, 2.18), (2.24, 2.18)], "#4A4A50")
    c.path([(x0, 0), (x0 + PW, 0), (x0 + PW, PH), (x0, PH), (x0, 0)], color="ink", width=1.0)


@figure("f12-10-street", size=(W, H), aspect="equal",
        alt="One street drawn twice. Left, as a person sees it: a green lawn and tree, a red ball and a blue ball on the grass, a lamp post, and a house with a red roof and window bars. Right, a model "
            "of what a dog may sense: the grass, the tree, the roof and the first ball are shades of dull yellow, the second ball is still blue, and the fine lines are gone. On the pavement a trail of "
            "footprints gets darker from left to right, and a dark smudge lies round the foot of the lamp post.")
def street(c):
    c.view(0, W, 0, H)
    scene(c, 0.01, False)
    scene(c, W - PW - 0.01, True)
    head(c, 0.01 + PW / 2, H - 0.14, "a person")
    head(c, W - 0.01 - PW / 2, H - 0.14, "a dog (a model)")
