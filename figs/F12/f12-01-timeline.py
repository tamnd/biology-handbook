"""F12, Chapter 1, fig:f12-01-timeline (06-how-we-found-out.md). Six finds on a line of time, in thousands of years before today."""

import numpy as np

from _f12_01 import CRUST, FAINT, GREY, PALE, bowl, closed, line, oval, say, under, w, yeast
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
LEFT, RIGHT, YL = 0.32, W - 0.22, 1.78


def tx(age):
    """The place of an age in years on the line, from 15,000 years ago at the left to today at the right."""
    return LEFT + (RIGHT - LEFT) * (15000 - age) / 15000


def crumbs(c, x, y):
    rs = sh.rng("crumbs")
    for u, v, a in ((-0.24, -0.06, 0.13), (0.06, 0.07, 0.15), (0.29, -0.08, 0.10)):
        c.polygon(oval(0, 0, a, a * 0.7) * (1 + 0.12 * rs.uniform(-1, 1, (48, 1))) + np.array([x + u, y + v]), fill=GREY, color="ink", width=0.8)
        for k in range(4):
            c.polygon(oval(x + u + rs.uniform(-0.5, 0.5) * a, y + v + rs.uniform(-0.3, 0.3) * a, 0.13 * a), fill="white", color=None)


def pit(c, x, y):
    c.path([(x - 0.46, y + 0.16), (x - 0.30, y + 0.16)], width=1.4)
    c.path([(x + 0.30, y + 0.16), (x + 0.46, y + 0.16)], width=1.4)
    c.polygon(under(x, y + 0.16, 0.60, 0.40), fill=FAINT, color=None)
    c.path(under(x, y + 0.16, 0.60, 0.40), width=1.4)
    for v, s in ((0.06, 0.42), (-0.10, 0.32)):
        c.path([(x - s / 2, y + v), (x + s / 2 - 0.06, y + v)], width=1.0)
        for u in np.linspace(-0.34, 0.20, 6) * s / 0.5:
            c.path([(x + u * 0.8 - 0.02, y + v + 0.045), (x + u * 0.8 + 0.01, y + v), (x + u * 0.8 - 0.02, y + v - 0.045)], width=0.7)
        c.polygon(oval(x + s / 2 - 0.02, y + v, 0.05, 0.036), fill="white", color="ink", width=0.8)


def drink(c, x, y):
    c.polygon(closed((x - 0.09, y + 0.24), (x - 0.10, y + 0.12), (x - 0.24, y - 0.02), (x - 0.18, y - 0.20), (x, y - 0.24), (x + 0.18, y - 0.20), (x + 0.24, y - 0.02), (x + 0.10, y + 0.12),
                     (x + 0.09, y + 0.24), n=6), fill=PALE, color="ink", width=1.2)
    c.path([(x - 0.14, y + 0.245), (x + 0.14, y + 0.245)], width=2.0)
    line(c, (x - 0.21, y + 0.02), (x, y - 0.02), (x + 0.21, y + 0.02), width=0.8)


def pot(c, x, y):
    c.polygon(under(x, y + 0.16, 0.56, 0.38), fill=PALE, color=None)
    c.polygon(under(x, y + 0.04, 0.50, 0.24), fill="white", color=None)
    bowl(c, x, y + 0.16, 0.56, 0.38)
    c.path([(x - 0.25, y + 0.04), (x + 0.25, y + 0.04)], width=0.8)
    for u, v in ((-0.13, -0.04), (0.02, -0.11), (0.12, -0.02), (-0.02, 0.0)):
        c.polygon(oval(x + u, y + v, 0.028), fill="white", color="ink", width=0.7)


def sieve(c, x, y):
    c.polygon([(x - 0.26, y + 0.18), (x - 0.17, y - 0.20), (x + 0.17, y - 0.20), (x + 0.26, y + 0.18)], fill=PALE, color="ink", width=1.2)
    for j, n in enumerate((5, 4, 4)):
        for u in np.linspace(-0.5, 0.5, n) * (0.34 - 0.06 * j):
            c.polygon(oval(x + u, y + 0.09 - 0.11 * j, 0.018, n=16), fill="white", color="ink", width=0.5)


def beer(c, x, y):
    c.polygon([(x - 0.40, y + 0.20), (x - 0.34, y - 0.20), (x - 0.10, y - 0.20), (x - 0.04, y + 0.20)], fill=CRUST, color="ink", width=1.2)
    c.path([(x - 0.40, y + 0.13), (x - 0.04, y + 0.13)], color="white", width=2.4)
    yeast(c, x + 0.20, y - 0.02, 0.12)


#        the age of the mark, the place and the side of the picture, two lines of words, the picture
FINDS = [(14400, 0.62, 1, ("14,400: crumbs of", "flat bread, Jordan"), crumbs), (9200, 1.75, -1, ("9,200: pit with", "fish bones, Sweden"), pit),
         (9000, 2.22, 1, ("9,000: drink of rice", "and honey, China"), drink), (8500, 3.14, -1, ("8,500: milk fat", "in pots, Turkey"), pot),
         (7500, 3.88, 1, ("8,000 to 7,000: sieves", "for cheese, Poland"), sieve), (3300, 4.52, -1, ("3,300: beer with", "yeast, Egypt"), beer)]


@figure("f12-01-timeline", size=(W, H), aspect="equal",
        alt="A line of time from 15,000 years ago to today, with six finds, each with a small picture. 14,400 years ago: crumbs of flat bread, Jordan. 9,200 years ago: a pit "
            "with fish bones, Sweden. About 9,000 years ago: a drink of rice and honey, China. More than 8,500 years ago: milk fat in pots, Turkey. 8,000 to 7,000 years ago: "
            "sieves for cheese, Poland. About 3,300 years ago: beer with yeast, Egypt.")
def timeline(c):
    c.view(0, W, 0, H)
    for age, x, side, words, icon in FINDS:
        y = YL + side * 0.86
        c.path([(tx(age), YL + side * 0.05), (tx(age), YL + side * 0.20), (x, YL + side * 0.36), (x, YL + side * 0.50)], color="muted", width=0.8)
        icon(c, x, y)
        top = y + 0.62 if side > 0 else y - 0.44
        say(c, x, top, words[0])
        say(c, x, top - 0.18, words[1])
    c.arrow((LEFT - 0.10, YL), (W - 0.02, YL), width=1.8)
    for age in (15000, 10000, 5000, 0):
        c.path([(tx(age), YL - 0.05), (tx(age), YL + 0.05)], width=1.4)
    c.path([(tx(8000), YL), (tx(7000), YL)], color="accent", width=4.0)
    for age, *_ in FINDS:
        if age != 7500:
            c.polygon(oval(tx(age), YL, 0.045, n=24), fill="accent", color="white", width=0.5)
    say(c, tx(15000) + 0.06, YL - 0.18, "15,000 years ago")
    say(c, tx(10000), YL + 0.18, "10,000")
    say(c, tx(5000), YL + 0.18, "5,000")
    say(c, tx(0) - 0.10, YL - 0.18, "today")
