"""M2, Chapter 4, fig:m2-04-ten-steps. The strip of the ten steps of glycolysis with every carbon numbered."""

import numpy as np
from _m2_04 import bond, carbon, card, chain, coin, down, inch, oxygen, phos, pills, square, swap
from bhb.figlib import figure

PITCH, TOP, LOW_ROW = 1.052, 0.0, -1.80


def glucose(c, x, y, p6=True):
    """The ring of glucose with carbon 1 at the right, and carbon 6 outside it at the upper left."""
    at = {1: 0, 2: -60, 3: -120, 4: 180, 5: 120}
    ps = {n: np.array([x + 0.2 * np.cos(np.radians(a)), y + 0.2 * np.sin(np.radians(a))]) for n, a in at.items()}
    ox = np.array([x + 0.2 * np.cos(np.radians(60)), y + 0.2 * np.sin(np.radians(60))])
    ps[6] = ps[5] + (-0.18, 0.05)
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6)):
        bond(c, ps[a], ps[b])
    for n in (5, 1):
        u = (ox - ps[n]) / np.hypot(*(ox - ps[n]))
        bond(c, ps[n], ox - 0.06 * u)
    c.label(ox, r"\mathrm{O}", pos="center")
    for n, p in ps.items():
        carbon(c, p, n)
    if p6:
        q = ps[6] + (-0.14, -0.13)
        bond(c, ps[6], q)
        phos(c, q)


def fructose(c, x, y, p1=False):
    """The ring of fructose: five corners, with carbons 1 and 6 outside it."""
    at = {2: 18, 3: -54, 4: -126, 5: 162}
    ps = {n: np.array([x + 0.17 * np.cos(np.radians(a)), y + 0.17 * np.sin(np.radians(a))]) for n, a in at.items()}
    ox = np.array([x, y + 0.17])
    ps[6], ps[1] = ps[5] + (-0.13, 0.13), ps[2] + (0.13, 0.13)
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6)):
        bond(c, ps[a], ps[b])
    for n in (5, 2):
        u = (ox - ps[n]) / np.hypot(*(ox - ps[n]))
        bond(c, ps[n], ox - 0.06 * u)
    c.label(ox, r"\mathrm{O}", pos="center")
    for n, p in ps.items():
        carbon(c, p, n)
    for n, side in ((6, -1), (1, 1)):
        if n == 6 or p1:
            q = ps[n] + (side * 0.10, -0.155)
            bond(c, ps[n], q)
            phos(c, q)


def open_chain(c, x, y, cut=False):
    """The six carbons in a row, whole or cut between 3 and 4."""
    s, g = 0.149, 0.07
    if not cut:
        ps = chain(c, (x - 2.5 * s, y), (1, 2, 3, 4, 5, 6), s)
    else:
        ps = chain(c, (x - 2.5 * s - g / 2, y), (1, 2, 3), s) | chain(c, (x + 0.5 * s + g / 2, y), (4, 5, 6), s)
        oxygen(c, ps[4], ps[4] + (0, 0.2))
    oxygen(c, ps[2], ps[2] + (0, 0.2))
    for n in (1, 6):
        bond(c, ps[n], ps[n] - (0, 0.165))
        phos(c, ps[n] - (0, 0.165))


def half(c, x, y, o=None, p=(), double=False):
    """The chain of three pills; o: the place with C=O, p: the places with a phosphate below."""
    ps = pills(c, (x - 0.295, y), double=double)
    if o is not None:
        oxygen(c, ps[o], ps[o] + (0, 0.2))
    for k in p:
        bond(c, ps[k], ps[k] - (0, 0.165))
        phos(c, ps[k] - (0, 0.165))


ATP = (lambda c, p: coin(c, p, 3, word=None), lambda c, p: coin(c, p, 2, word=None))


@figure("m2-04-ten-steps", size=(5.35, 3.58), alt="Ten panels in two rows, each with a molecule above and what it"
        " becomes below. Carbons are numbered discs, phosphates are discs marked P.")
def draw(c):
    inch(c)
    acts = ((0, 3, 1, TOP, "Pay"), (3, 5, 3, TOP, "Cut"), (0, 1, 0, LOW_ROW, "Earn"), (1, 5, 1, LOW_ROW, "Hand over"))
    for a, b, k, y, name in acts:
        card(c, a * PITCH + 0.02, y - 1.72, b * PITCH - 0.02, y)
        c.text(((k + 0.54) * PITCH, y - 0.10), name, pos="center", size="small")
    for k in range(10):
        x, y = (k % 5 + 0.5) * PITCH, TOP if k < 5 else LOW_ROW
        c.text((x - 0.5 * PITCH + 0.06, y - 0.10), rf"\textbf{{{k + 1}}}", pos="right", gap=0)
        up, low = y - 0.46, y - 1.40
        y0, y1 = y - 0.76, y - 1.09
        down(c, x, y0, y1, full=k + 1 in (1, 3, 10))
        if k == 0:
            glucose(c, x + 0.03, up, False)
            glucose(c, x + 0.10, low - 0.02)
        elif k == 1:
            glucose(c, x + 0.10, up)
            fructose(c, x, low)
        elif k == 2:
            fructose(c, x, up)
            fructose(c, x, low, True)
        elif k == 3:
            open_chain(c, x, up)
            open_chain(c, x, low, True)
        elif k == 4:
            ps = chain(c, (x - 0.156, up), (1, 2, 3), 0.156)
            oxygen(c, ps[2], ps[2] + (0, 0.2))
            bond(c, ps[1], ps[1] - (0, 0.165))
            phos(c, ps[1] - (0, 0.165))
            half(c, x, low, 0, (2,))
        elif k == 5:
            half(c, x, up, 0, (2,))
            half(c, x, low, 0, (0, 2))
            swap(c, x, y0, y1, lambda c, p: square(c, p, False, word=None), lambda c, p: square(c, p, True, word=None))
            phos(c, (x - 0.26, y0 - 0.06))
            c.spline([(x - 0.18, y0 - 0.07), (x - 0.08, y0 - 0.13), (x - 0.05, y1 + 0.1)], color="muted", width=0.8)
        elif k == 6:
            half(c, x, up, 0, (0, 2))
            half(c, x, low, 0, (2,))
        elif k == 7:
            half(c, x, up, 0, (2,))
            half(c, x, low, 0, (1,))
        elif k == 8:
            half(c, x, up, 0, (1,))
            half(c, x, low, 0, (1,), True)
            c.spline([(x + 0.05, y0 - 0.10), (x + 0.11, y0 - 0.17), (x + 0.17, y0 - 0.18)], color="muted", width=0.8,
                     arrow="->")
            c.label((x + 0.17, y0 - 0.18), r"\mathrm{H_{2}O}", pos="right")
        else:
            half(c, x, up, 0, (1,), True)
            half(c, x, low, 0)
            oxygen(c, (x, low), (x, low + 0.2))
        if k in (0, 2):
            swap(c, x, y0, y1, *ATP)
        if k in (6, 9):
            swap(c, x, y0, y1, *ATP[::-1])
