"""M2, Chapter 10, fig:m2-10-opening-plate. One bowl of fava beans, two children, and two days between the pictures."""

from _m2_10 import SHIRT, SHIRT2, bean, face, inch, limb, pod
from bhb.figlib import BACK, figure


def child(c, x, y, r, girl, shirt):
    """A child behind the table: head, body and two arms that reach the edge of the table at the height y."""
    w = 1.45 * r
    c.spline([(x - w, y), (x - 0.95 * w, y + 0.36), (x - 0.4 * w, y + 0.52), (x + 0.4 * w, y + 0.52), (x + 0.95 * w, y + 0.36), (x + w, y)],
             closed=True, color="ink", width=0.8, fill=shirt)
    c.path([(x, y + 0.47), (x, y + 0.62)], color="#e8c4a0", width=9)
    face(c, x, y + 0.56 + 0.98 * r, r, girl=girl)


def glass(c, x, y, liquid):
    """A glass with a liquid, on the ground at the height y."""
    c.path([(x - 0.135, y + 0.02), (x + 0.135, y + 0.02), (x + 0.165, y + 0.42), (x - 0.165, y + 0.42)], closed=True, color=None, fill=liquid)
    c.path([(x - 0.18, y + 0.62), (x - 0.135, y), (x + 0.135, y), (x + 0.18, y + 0.62)], color="ink", width=1.1)


@figure("m2-10-opening-plate", size=(5.29, 2.75),
        alt="A drawing in two halves. Left, the first day: a boy and his older sister sit at a table with one bowl of green"
            " fava beans between them. Right, two days later: the face of the boy with yellow eyes beside a glass of dark"
            " brown urine, and the face of his sister with white eyes beside a glass of pale yellow urine.")
def draw(c):
    inch(c)
    # the first day
    child(c, 0.62, 0.62, 0.27, False, SHIRT)
    child(c, 1.88, 0.62, 0.31, True, SHIRT2)
    c.path([(0.0, 0.62), (2.5, 0.62), (2.5, 0.52), (0.0, 0.52)], closed=True, color="ink", width=0.9, fill="#d9b98c")
    for x in (0.18, 2.32):
        c.path([(x, 0.52), (x, 0.06)], color="ink", width=3.2)
    limb(c, [(0.36, 0.80), (0.56, 0.68), (0.86, 0.68)], 6.0, SHIRT)
    limb(c, [(2.16, 0.82), (1.94, 0.68), (1.64, 0.68)], 6.0, SHIRT2)
    for k, (x, y) in enumerate(((1.10, 0.90), (1.20, 0.93), (1.30, 0.92), (1.40, 0.90), (1.15, 0.99), (1.26, 1.01), (1.36, 0.98))):
        bean(c, x, y, 0.075, 37 * k)
    c.path([(0.96, 0.90), (1.54, 0.90), (1.44, 0.68), (1.34, 0.63), (1.16, 0.63), (1.06, 0.68)], closed=True, color="ink", width=1.0, fill="#cfe0ee")
    pod(c, 0.28, 0.67, 0.17, 6, 3)
    pod(c, 2.26, 0.67, 0.17, -5, 3)
    c.text((1.25, -0.12), "the first day", pos="center")
    c.path([(2.72, 0.0), (2.72, 2.2)], color="muted", width=0.8, dash="dashed")
    # two days later
    c.path([(2.92, 0.06), (5.22, 0.06)], color="ink", width=1.0, layer=BACK)
    face(c, 3.30, 1.55, 0.34, white="#f3cf3a", skin="#efd9a4", sad=True)
    face(c, 4.55, 1.55, 0.34, girl=True, skin="#e8c4a0")
    glass(c, 3.30, 0.07, "#4a2412")
    glass(c, 4.55, 0.07, "#f6e9a0")
    c.text((4.07, -0.12), "two days later", pos="center")
