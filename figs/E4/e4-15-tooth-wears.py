"""E4, Chapter 15, fig:e4-15-tooth-wears (04-horses-are-a-bush.md, mech:e4-15-tooth-wears). One cheek tooth of a horse at three ages,
cut lengthwise. A drawing with simple shapes: the crown in the jaw is long, half as long, and gone. The ages are rounded."""

import numpy as np

from _e4_15 import IVORY, curve, lead, line, say, w
from bhb.figlib import figure, tint

PANELS = 3
W, H = w(1), 3.1
GUM = 2.30
UP = 0.24                       # the height above the gum
WIDE = 0.62


def cut_tooth(c, x, store, folds, root):
    """The tooth cut lengthwise: dentine pale, enamel dark. `store` is the part in the jaw."""
    h = WIDE / 2
    top, low = GUM + UP, GUM - store
    # the roots
    for d in (-1, 1):
        c.polygon(curve([(x + d * 0.03, low + 0.04), (x + d * 0.08, low - 0.5 * root), (x + d * 0.17, low - root), (x + d * 0.25, low - 0.55 * root), (x + d * h * 0.95, low + 0.04)], 6), fill=tint("membrane", 0.72), color="ink", width=0.7)
    ridges = [-h + 0.02, -0.17, -0.07, 0.07, 0.17, h - 0.02] if folds else [-h + 0.02, h - 0.02]
    surface = []
    for a, b in zip(ridges, ridges[1:]):
        surface += [(x + a, top), (x + a + 0.025, top - 0.022), (x + (a + b) / 2, top - 0.05 if folds else top - 0.035), (x + b - 0.025, top - 0.022)]
    surface += [(x + ridges[-1], top)]
    c.polygon([*surface, (x + h - 0.01, low + 0.06), (x + h * 0.8, low), (x - h * 0.8, low), (x - h + 0.01, low + 0.06)], fill=IVORY, color=None)
    c.path([(x - h + 0.02, top + 0.012), (x - h + 0.01, low + 0.06), (x - h * 0.8, low)], color="ink", width=2.4)
    c.path([(x + h - 0.02, top + 0.012), (x + h - 0.01, low + 0.06), (x + h * 0.8, low)], color="ink", width=2.4)
    c.path([(x - h * 0.8, low), (x, low - 0.01), (x + h * 0.8, low)], color="ink", width=0.7)
    c.path(surface, color="ink", width=0.7)
    if folds:
        deep = max(store - 0.16, 0.1)
        for d in (-1, 1):
            c.polygon([(x + d * 0.07, top + 0.005), (x + d * 0.085, GUM - 0.6 * deep), (x + d * 0.12, GUM - deep), (x + d * 0.155, GUM - 0.6 * deep), (x + d * 0.17, top + 0.005), (x + d * 0.12, top - 0.05)], fill=tint("membrane", 0.62), color=None)
            c.path([(x + d * 0.07, top + 0.012), (x + d * 0.085, GUM - 0.6 * deep), (x + d * 0.12, GUM - deep), (x + d * 0.155, GUM - 0.6 * deep), (x + d * 0.17, top + 0.012)], color="ink", width=1.7)


@figure("e4-15-tooth-wears", size=(W, H), aspect="equal",
        alt="Three panels of one cheek tooth of a horse in cut view, standing in the jaw, with a level line at the gum. (a) Young, 5 years: a tall crown reaches far down. (b) Middle, 15 years: the"
            " same height stands above the gum, but the part in the jaw is about half as long. (c) Old, 25 years: a stump with short roots. Dark lines are enamel. An arrow points up and is"
            " labelled rises.")
def tooth_wears(c):
    c.view(0, W, 0, H)
    xs = (0.98, 2.65, 4.32)
    for x, store, folds, root in zip(xs, (1.45, 0.72, 0.10), (True, True, False), (0.10, 0.20, 0.26)):
        low = GUM - store - root - 0.10
        c.polygon([(x - 0.62, 0.36), (x + 0.62, 0.36), (x + 0.62, GUM - 0.07), (x - 0.62, GUM - 0.07)], fill=tint("muted", 0.82), color="muted", width=0.6)
        c.polygon(curve([(x - 0.35, GUM - 0.07), (x - 0.35, (GUM + low) / 2), (x - 0.28, low + 0.05), (x, low), (x + 0.28, low + 0.05), (x + 0.35, (GUM + low) / 2), (x + 0.35, GUM - 0.07)], 8), fill="white", color="muted", width=0.5)
        for d in (-1, 1):
            c.polygon(curve([(x + d * 0.62, GUM - 0.08), (x + d * 0.62, GUM + 0.01), (x + d * 0.42, GUM + 0.02), (x + d * 0.325, GUM), (x + d * 0.33, GUM - 0.08)], 5, closed=True), fill=tint("signal", 0.62), color="ink", width=0.5)
        cut_tooth(c, x, store, folds, root)
    line(c, (0.16, GUM), (5.16, GUM), dash="dashed", width=0.7, color="muted")
    c.path([(xs[1], 0.62), (xs[1], 1.18)], color="accent", width=2.0, arrow="->")
    say(c, xs[1] + 0.08, 0.80, "rises", pos="right", color="accent")
    say(c, xs[0], 2.92, "enamel")
    lead(c, (xs[0] - 0.05, 2.83), (xs[0] - 0.07, GUM + UP + 0.03))
    say(c, xs[1], 2.92, "gum")
    lead(c, (xs[1] + 0.13, 2.84), (xs[1] + 0.45, GUM + 0.04))
    for x, words in zip(xs, ("(a)~young, 5 years", "(b)~middle, 15 years", "(c)~old, 25 years")):
        say(c, x, 0.15, words)
