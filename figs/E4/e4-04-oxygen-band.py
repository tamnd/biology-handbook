"""E4, Chapter 4, fig:e4-04-oxygen-band (06-oxygen-as-a-band.md). Oxygen in the air through time as a band between limits.

Limits, in parts of the present level: sulfur below 1e-5 (Pavlov and Kasting 2002); river grains below 1.5e-4 at 2,415 (Johnson and co-workers
2014); ups and downs from 2,430 to 2,220 (Poulton and co-workers 2021); chromium below 1e-3 from 1,800 to 800 (Planavsky and co-workers 2014);
north China above 0.04 at 1,400 (Zhang and co-workers 2016); up to about a fifth (Holland 2006); models from a few percent to a half before 420
(Krause and co-workers 2022, Mills and co-workers 2023); charcoal above 0.7 after 400 (Belcher and McElwain 2008). No edge is a measured curve."""

import math

from _e4_04 import CODE, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
X0, X1, Y0, Y1 = 0.62, W - 0.12, 0.52, H - 0.34


def X(age):
    return X0 + (3500 - age) * (X1 - X0) / 3500


def Y(part):
    return Y0 + (math.log10(part) + 7) * (Y1 - Y0) / 8


def limit(c, a, b, part, up, high=0.24):
    """A limit from the age a to the age b; the arrow shows on which side of it the level lies."""
    c.segment((X(a), Y(part)), (X(b), Y(part)), color="ink", width=1.6)
    m = (X(a) + X(b)) / 2
    c.arrow((m, Y(part)), (m, Y(part) + (high if up else -high)), color="ink", width=1.0)


@figure("e4-04-oxygen-band", size=(W, H), aspect="equal",
        alt="A plot of the part of the present level of oxygen, in steps of ten from one ten-millionth to ten, against time from 3,500 million years ago to today. The shaded band lies below"
            " one hundred-thousandth before 2,430 and fades downwards. From 2,430 to 2,220 it is a tall hatched column. From 2,220 to 800 it lies between one thousandth and one fifth, and"
            " from 800 to 420 between one hundredth and one half. After 400 it lies between 0.7 and 1.5, and it ends at 1. Arrows mark the limits.")
def band(c):
    c.view(0, W, 0, H)
    # before the change the band has an upper edge and no lower one
    top, low, n = Y(1e-5), Y0, 14
    for k in range(n):
        y = top - (top - low) * k / n
        c.polygon(rect(X(3500), y - (top - low) / n, X(2430), y), fill=tint("plastid", 0.5 + 0.5 * k / n), color=None)
    # the ups and downs
    a, b, y0, y1 = X(2430), X(2220), Y0, Y(0.2)
    c.polygon(rect(a, y0, b, y1), fill=tint("plastid", 0.85), color=None)
    d, y = b - a, y0 - (b - a)
    while y < y1:
        lo, hi = max(y, y0), min(y + d, y1)
        c.segment((a + lo - y, lo), (a + hi - y, hi), color="plastid", width=0.6)
        y += 0.085
    c.path([(a, y0), (a, y1), (b, y1), (b, y0)], color="plastid", width=0.8)
    # the later band
    pts = [(2220, 0.2), (800, 0.2), (780, 0.5), (420, 0.5), (400, 1.5), (120, 1.5), (0, 1.0), (120, 0.75), (400, 0.7), (420, 0.01), (780, 0.01), (800, 1e-3), (2220, 1e-3)]
    c.polygon([(X(t), Y(v)) for t, v in pts], fill=tint("plastid", 0.5), color="plastid", width=0.8)
    c.circle((X(0), Y(1)), 0.04, fill="ink", color="ink", width=0.5, n=24)
    # axes
    c.path([(X0, Y1), (X0, Y0), (X1, Y0)], color="ink", width=0.8)
    for k in range(-7, 2):
        y = Y(10.0**k)
        c.segment((X0 - 0.05, y), (X0, y), color="ink", width=0.8)
        say(c, X0 - 0.08, y, {0: "1", 1: "10"}.get(k, f"$10^{{{k}}}$"), pos="left", gap=0)
    for t in range(0, 3501, 500):
        c.segment((X(t), Y0 - 0.05), (X(t), Y0), color="ink", width=0.8)
        say(c, X(t), Y0 - 0.17, f"{t // 1000},{t % 1000:03d}" if t >= 1000 else str(t))
    say(c, (X0 + X1) / 2, 0.1, "million years ago")
    say(c, 0.1, H - 0.13, "part of the present level", pos="right", gap=0)
    # the limits
    limit(c, 3400, 2470, 1e-5, False, 0.36)
    say(c, X(2935), Y(1e-5) + 0.13, "sulfur")
    limit(c, 2475, 2355, 1.5e-4, False, 0.3)
    say(c, X(2475) - 0.06, Y(1.5e-4), "river grains", pos="left", gap=0)
    limit(c, 1800, 800, 1e-3, False, 0.3)
    say(c, X(1300), Y(1e-3) - 0.43, "chromium on land")
    limit(c, 1440, 1360, 0.04, True, 0.17)
    say(c, X(1400), Y(0.2) + 0.13, "mud in north China")
    limit(c, 400, 60, 0.7, True, 0.3)
    c.segment((X(230), Y(0.62)), (X(230), Y(0.007)), color="muted", width=0.7)
    say(c, X1 + 0.06, Y(0.0035), "charcoal", pos="left", gap=0)
