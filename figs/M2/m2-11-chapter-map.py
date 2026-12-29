"""M2, Chapter 11, fig:m2-11-chapter-map. The map of the volume with the part of this chapter, and six stops."""

import numpy as np
from _m2_11 import carbon, card, coin, droplet, inch, lines, metabolic_map
from bhb.figlib import figure, tint

W, H = 1.06, 1.12


def where(c, x, y):
    c.segment((x - 0.3, y + 0.2), (x + 0.3, y + 0.2), width=1.4)
    c.segment((x, y - 0.24), (x, y + 0.25), width=1.6)
    for s, own in ((-1, 0.2), (1, 0.09)):
        a = x + 0.3 * s
        c.path([(a - 0.12, y - 0.12), (a, y + 0.2), (a + 0.12, y - 0.12)], color="muted", width=0.7)
        c.segment((a - 0.15, y - 0.12), (a + 0.15, y - 0.12), width=1.6)
        c.polygon([(a - 0.1, y - 0.1), (a + 0.1, y - 0.1), (a + 0.1, y - 0.1 + own), (a - 0.1, y - 0.1 + own)], fill="accent", color="accent", width=0.4, layer=4)


def door(c, x, y):
    droplet(c, (x - 0.28, y), 0.16, n=14, fats=0)
    c.arrow((x - 0.05, y), (x + 0.2, y), width=1.2)
    for a, b in ((y + 0.06, y + 0.28), (y - 0.28, y - 0.06)):
        c.polygon([(x + 0.25, a), (x + 0.32, a), (x + 0.32, b), (x + 0.25, b)], fill=tint("protein", 0.6), color="protein", width=0.8)


def four(c, x, y):
    for k in range(4):
        t = np.radians(np.linspace(80 - 90 * k, 14 - 90 * k, 14))
        c.path(np.stack([x + 0.23 * np.cos(t), y + 0.23 * np.sin(t)], axis=1), width=1.4, arrow="->")
        a = np.radians(90 - 90 * k)
        c.circle((x + 0.23 * np.cos(a), y + 0.23 * np.sin(a)), 0.035, n=16, fill="ink", color="ink", width=0.4, layer=4)


def count(c, x, y):
    for k in range(3):
        coin(c, (x - 0.24, y - 0.16 + 0.15 * k), r=0.1, word=None)
    c.text((x + 0.14, y), r"\textbf{106}")


def liver(c, x, y):
    c.spline([(x - 0.38, y + 0.02), (x - 0.28, y + 0.2), (x, y + 0.2), (x + 0.36, y + 0.13), (x + 0.2, y + 0.0), (x - 0.02, y - 0.1), (x - 0.24, y - 0.23)],
             closed=True, fill=tint("protein", 0.72), color="ink", width=1.0)


def ring(c, x, y):
    t = np.radians(np.linspace(80, -250, 60))
    c.path(np.stack([x + 0.08 + 0.2 * np.cos(t), y - 0.02 + 0.2 * np.sin(t)], axis=1), width=1.4, arrow="->")
    for k in range(2):
        carbon(c, (x - 0.38 + 0.15 * k, y + 0.2), "", True, 0.055)


STOPS = [("1", "where it goes", where), ("2", "the way in", door), ("3", "four steps", four),
         ("4", "count the ATP", count), ("5", "liver fuel", liver), ("6", "fat to sugar?", ring)]


@figure(
    "m2-11-chapter-map",
    size=(5.35, 2.65),
    alt=(
        "On the left the small grey map of metabolism; the lines from fat to fatty acids, to acetyl-CoA and to the ketone bodies are coloured."
        " On the right six numbered boxes in two rows, joined by arrows. 1, where it goes: a balance. 2, the way in: a droplet and a door."
        " 3, four steps: four arrows in a ring. 4, count the ATP: three coins and the number 106. 5, liver fuel: a liver. 6, fat to"
        " sugar?: two carbon atoms beside a ring."
    ))
def chapter_map(c):
    inch(c)
    metabolic_map(c, lit=11, at=(-0.05, 0.22), width=1.6, tone="accent")
    lines(c, (0.75, -0.1), "the part of|this chapter")
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 2.3 + 1.2 * (k % 3), 1.35 - 1.3 * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.1, y + H / 2 - 0.12), r"\textbf{" + n + "}")
        icon(c, x + 0.02, y + 0.06)
        c.text((x, y - H / 2 + 0.13), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.01, y), (x + 1.2 - W / 2 - 0.01, y), color="muted", width=1.1)
    y = 1.35 - H / 2 - 0.09
    c.path([(4.7, 1.35 - H / 2), (4.7, y), (2.3, y), (2.3, 0.05 + H / 2)], color="muted", width=1.1, arrow="->")
