"""F7, Chapter 7, fig:f7-07-race. Why water does not sort DNA, and a net does."""

import numpy as np
from _f7_07 import CODE, PALE, card, inch, minus, say, wave  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 3
LONG = (0.32, 0.64, 1.28)
XS = (-0.5, 0.0, 0.5)


def snake(x, top, long, step=0.32, high=0.075):
    return wave(x, top, long, high, step, -90.0, 14)


@figure(
    "f7-07-race",
    size=(5.32, 2.95),
    alt=(
        "Three panels with a short, a middle and a long thread of DNA. Panel a: the threads carry one, two and four "
        "minus signs, and the arrow of the pull and the arrow of the drag at each thread grow in the same way. "
        "Panel b: in water the three threads have their middles on one dashed line below the start. Panel c: among the fibres of a "
        "net, drawn as grey dots, the short thread is far ahead, the middle one follows, and the long one is near the start."
    ))
def race(c):
    inch(c)
    top, low, w = 1.25, -1.25, 1.72
    for k in range(3):
        x = k * (w + 0.06)
        card(c, x - w / 2, low, x + w / 2, top, fill=PALE if k == 1 else "white")
        say(c, x, low - 0.15, f"({'abc'[k]})")
    # (a) the forces
    for dx, long, n in zip(XS, LONG, (1, 2, 4), strict=True):
        y = 0.1 + long / 2
        c.path(wave(dx, y, long, 0.03, 0.16, -90.0), color="dna", width=2.0)
        for j in range(n):
            minus(c, dx, y - (j + 0.5) * long / n)
        c.arrow((dx, 0.1 - long / 2 - 0.03), (dx, 0.1 - long / 2 - 0.03 - 0.1 * n), color="accent", width=1.6)
        c.arrow((dx, 0.1 + long / 2 + 0.03), (dx, 0.1 + long / 2 + 0.03 + 0.1 * n), color="muted", width=1.6)
    say(c, -0.36, 0.98, "drag", color="muted")
    say(c, -0.4, -0.95, "pull", color="accent")
    # (b) open water
    x = w + 0.06
    c.segment((x - 0.72, 0.93), (x + 0.72, 0.93), color="ink", width=0.9)
    say(c, x, 1.08, "start")
    for dx, long in zip(XS, LONG, strict=True):
        c.path(wave(x + dx, -0.02 + long / 2 - 0.2, long, 0.045, 0.2, -90.0), color="dna", width=2.0)
    c.segment((x - 0.72, -0.22), (x + 0.72, -0.22), color="muted", width=0.9, dash="dashed", layer=BACK)
    c.arrow((x - 0.72, 0.9), (x - 0.72, -0.18), color="accent", width=1.4)
    say(c, x, -1.07, "water")
    # (c) the net
    x = 2 * (w + 0.06)
    rng = np.random.default_rng(5)
    c.segment((x - 0.72, 0.93), (x + 0.72, 0.93), color="ink", width=0.9)
    say(c, x, 1.08, "start")
    starts = (-0.62, -0.06, 0.88)
    # the net: the fibres stand at the turns of each thread, so that it winds between them
    for i, dx in enumerate((-0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75)):
        for j in range(11):
            y = 0.8 - 0.16 * j
            if dx in XS:
                px = x + dx + (0.028 if j % 2 else -0.028)
            else:
                px = x + dx + rng.normal(0, 0.02)
            if y > -0.95:
                c.circle((px, y), 0.026, fill=tint("muted", 0.25), color=None, layer=BACK)
    for dx, long, y in zip(XS, LONG, starts, strict=True):
        j = round((0.8 - y) / 0.16 - 0.5)
        y0 = 0.8 - 0.16 * (j + 0.5)
        s = np.linspace(0, long, 60)
        side = 1 if j % 2 else -1
        c.path(np.stack([x + dx + side * 0.075 * np.cos(np.pi * (s / 0.16 + 0.5) - np.pi / 2) * -1, y0 - s], axis=1), color="dna", width=2.0)
    say(c, x, -1.07, "net")
