"""A2, Chapter 3, fig:a2-03-cell-travel (03-a-wall-that-renews-itself.md). One cell of the epidermis at four moments.

Times: the whole epidermis is renewed in 39 days (ref weinstein1984) or 47 to 48 days (ref iizuka1994); the horny layer takes about 20 of them in
young adults (ref grove1983). So about 19 to 28 days are left for the living part, that is about 3 to 4 weeks."""

import numpy as np
from _a2_03 import DERMIS, horny, living, oval, say, w, wave

from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.75
UM = 1 / 60
WIDE, GAP = 1.20, 0.13
TOP, HORNY, EPI = 2.12, 15, 70
assert [d - 20 for d in (39, 48)] == [19, 28]


def slice_of(c, x0, step):
    x1 = x0 + WIDE
    base, dead = TOP - EPI * UM, TOP - HORNY * UM
    f = lambda x: wave(x, base + 0.06, 0.14, WIDE, x0 + WIDE)
    low = base - 0.22
    xs = np.linspace(x0, x1, 60)
    c.polygon(np.vstack([[(x0, low), (x1, low)], np.stack([xs, f(xs)], axis=1)[::-1]]), fill=DERMIS, color=None)
    mid = x0 + WIDE / 2
    here = {}
    target = {1: 0, 2: 3}.get(step)

    places = living(c, x0, x1, f, dead, 0.165, seed=21)
    if target is not None:
        n = min((k for k in places if k[0] == target), key=lambda k: abs(places[k][0] - mid))
        here["at"] = places[n]
        x, y, a, b = places[n]
        c.polygon(np.array([(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]) * 1.0, fill="accent", color="ink", width=1.0)
        c.polygon(oval(x, y, a * 0.5, b * 0.55), fill="white", color="ink", width=0.6)
    horny(c, x0, x1, dead, TOP, HORNY, 0.55, seed=5)
    if step == 3:
        c.polygon([(mid - 0.27, dead + 0.005), (mid + 0.27, dead + 0.005), (mid + 0.25, dead + 0.050), (mid - 0.25, dead + 0.050)], fill="accent", color="ink", width=0.8)
    if step == 4:
        t = np.linspace(-0.27, 0.27, 12)
        up = 0.13 + 0.32 * (t + 0.27) ** 2
        c.polygon(np.vstack([np.stack([mid + t, TOP + up], axis=1), np.stack([mid + t, TOP + up + 0.045], axis=1)[::-1]]), fill="accent", color="ink", width=0.8)
    c.path([(x0, low), (x0, TOP), (x1, TOP), (x1, low), (x0, low)], color="ink", width=0.8)
    return low


@figure("a2-03-cell-travel", size=(W, H), aspect="equal",
        alt="Four slices through the same epidermis with one marked cell. 1, born: the cell stands in the lowest row and has a nucleus. 2, rises: it is flatter and lies in the fourth row. "
            "3, dies: it is a flat sheet without a nucleus at the bottom of the horny layer. 4, falls off: the flat sheet lifts from the surface. An arrow below the slices gives about 3 to 4 weeks for the "
            "way from 1 to 3 and about 3 weeks for the way from 3 to 4.")
def travel(c):
    c.view(0, W, 0, H)
    xs = [0.04 + k * (WIDE + GAP) for k in range(PANELS)]
    for k, (x, words) in enumerate(zip(xs, ("1  born", "2  rises", "3  dies", "4  falls off"), strict=True)):
        low = slice_of(c, x, k + 1)
        say(c, x + WIDE / 2, H - 0.12, words)
    y = low - 0.18
    m = [x + WIDE / 2 for x in xs]
    for a, b, words in ((m[0], m[2], "about 3 to 4 weeks"), (m[2], m[3], "about 3 weeks")):
        c.arrow((a + 0.04, y), (b - 0.04, y), color="ink", width=1.4)
        say(c, (a + b) / 2, y - 0.17, words)
    for a in (m[0], m[2], m[3]):
        c.path([(a, y - 0.06), (a, y + 0.06)], color="ink", width=1.2)
