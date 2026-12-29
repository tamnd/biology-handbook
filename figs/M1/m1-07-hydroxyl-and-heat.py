"""M1, Chapter 7, fig:m1-07-hydroxyl-and-heat (section 4). Proline, hydroxyproline and the temperatures at which triple helices come apart."""

import math

import numpy as np

from _m1_07 import inch, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.45
R = 0.29


def ring(c, x, y, oxygen):
    """Proline in a chain: the ring stands on its nitrogen (lower left) and its alpha carbon (lower right)."""
    top, cb, ca, n, cd = (np.array([x, y]) + R * np.array([math.cos(math.radians(90 - 72 * k)), math.sin(math.radians(90 - 72 * k))]) for k in range(5))
    say(c, *(n + (0.0, -0.01)), "N")

    def bond(p, q, a=0.0, b=0.0, **kw):
        d = (q - p) / np.linalg.norm(q - p)
        c.path([p + a * d, q - b * d], **{"color": "ink", "width": 1.5, **kw})

    bond(n, ca, 0.10)
    bond(ca, cb)
    bond(cd, n, 0, 0.11)
    bond(cb, top, 0, 0.0 if oxygen else 0.12)
    bond(top, cd, 0.0 if oxygen else 0.12)
    if oxygen:
        o = top + (0, 0.30)
        bond(top, o, 0, 0.10, color="accent", width=2.2)
        c.text((o[0] - 0.075, o[1] + 0.02), r"\strut\textbf{OH}", pos="right", color="accent", gap=0)
    else:
        c.text((top[0] - 0.075, top[1] + 0.02), r"\strut $\mathrm{CH_2}$", pos="right", gap=0)
    left, right = n + (-0.27, -0.16), ca + (0.27, -0.16)
    bond(n, left, 0.10)
    bond(ca, right)
    for p, m in ((left, -1), (right, 1)):
        for q in (-0.022, 0.022):
            c.path([p + (q, 0), p + (q, -0.18)], color="ink", width=1.3)
        say(c, p[0], p[1] - 0.27, "O")
        bond(p, p + (0.25 * m, 0.14))
        c.path([p + (0.25 * m, 0.14), p + (0.45 * m, 0.03)], color="muted", width=1.5, dash="densely dotted")


@figure("m1-07-hydroxyl-and-heat", size=(W, H), aspect="equal",
        alt="Top: two five-membered rings with a nitrogen in the chain. The left one, proline, has a CH2 at the top. The right one, hydroxyproline, has an OH there. "
            "Bottom: a temperature scale from 0 to 100 degrees Celsius with a dashed line at 37. Bars show where the ropes of short made peptides come apart: with proline "
            "31 to 41, with hydroxyproline 61 to 69, with fluoroproline a mark at 91. Two marks show human type I collagen: without hydroxyl groups 27, with them 43.")
def hydroxyl_and_heat(c):
    inch(c, W, H)
    say(c, 0.02, 3.36, "(a)", pos="right")
    say(c, 0.02, 1.76, "(b)", pos="right")
    for x, oxygen, words in ((1.45, False, "proline"), (3.85, True, "hydroxyproline")):
        ring(c, x, 2.72, oxygen)
        say(c, x, 1.90, words)
    x0, s, y0 = 0.62, 0.0425, 0.36

    def at(t):
        return x0 + s * t

    c.path([(at(0), y0), (at(100), y0)], color="ink", width=0.7)
    for t in range(0, 101, 20):
        c.path([(at(t), y0), (at(t), y0 - 0.05)], color="ink", width=0.7)
        say(c, at(t), y0 - 0.14, str(t))
    say(c, W - 0.02, y0 - 0.14, "°C", pos="left")
    c.path([(at(37), y0), (at(37), 1.60)], color="ink", width=0.9, dash="dashed")
    say(c, at(37), 1.70, "your body, 37 °C")
    y = 1.32                                        # human collagen
    c.circle((at(27), y), 0.05, fill="white", color="ink", width=1.3)
    c.circle((at(43), y), 0.05, fill="accent", color="accent", width=1.3)
    say(c, at(27) - 0.08, y, "without OH", pos="left")
    say(c, at(43) + 0.08, y, "with OH: human collagen, type I", pos="right")
    y = 0.72                                        # made peptides
    for a, b, look in ((31, 41, tint("ink", 0.45)), (61, 69, "accent")):
        c.path([(at(a), y - 0.055), (at(b), y - 0.055), (at(b), y + 0.055), (at(a), y + 0.055)], closed=True, fill=look, color=None)
    c.path([(at(91), y - 0.08), (at(91), y + 0.08)], color="ink", width=2.4)
    say(c, at(31) - 0.05, y, "made peptides: proline", pos="left")
    say(c, at(65), y + 0.19, "hydroxyproline")
    say(c, at(91), y + 0.19, "fluoroproline")
