"""A2, Chapter 7, fig:a2-07-tone-map (03-sound-that-becomes-a-wave-in-fluid.md). Three waves on the unrolled partition and the map of Greenwood 1990 for people, F = 165.4 (10^(2.1 x) - 0.88) with x from the far end. The form of the waves is drawn and not measured."""

import math

import numpy as np

from _a2_07 import FLUID, GREY, SHADE, say, w
from bhb.figlib import figure

W, H = w(1), 3.35
X0, X1 = 0.92, 5.06


def place(f):
    """The place of a tone as a part of the length from the window."""
    return 1 - math.log10(f / 165.4 + 0.88) / 2.1


def row(c, f, y, name):
    p = place(f)
    t = np.linspace(0, 1, 900)
    size = np.where(t < p, 0.16 * (t / p) ** 0.5 + 0.84 * np.exp(-(np.clip(p - t, 0, 1) / (0.10 + 0.16 * p)) ** 1.4), np.exp(-(np.abs(t - p) / 0.035) ** 1.5)) * 0.27
    size *= np.clip(t / 0.02, 0, 1)
    k = 2 * math.pi * (2.2 + 9 * np.clip(t / p, 0, 1.2) ** 5) / (0.35 + 0.75 * p)      # the waves get shorter towards the peak
    phase = np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(t))])
    phase += math.pi / 2 - np.interp(p, t, phase)
    x = X0 + t * (X1 - X0)
    c.polygon([*np.stack([x, y + size], axis=1), *np.stack([x, y - size], axis=1)[::-1]], fill=SHADE, color="none", width=0)
    c.path([(X0, y), (X1, y)], color=GREY, width=0.6)
    k = t < p + 0.15
    c.path(np.stack([x, y + size * np.sin(phase)], axis=1)[k], color="accent", width=1.3)
    say(c, 0.76, y, name, pos="left")
    return X0 + p * (X1 - X0)


@figure("a2-07-tone-map", size=(W, H), aspect="equal",
        alt="Three rows show the partition of the unrolled cochlea with the window at the left and the far end at the right. In each row a wave grows, peaks and "
            "dies. The peak for 8000 hertz lies near the window, at 19 parts in 100 of the length. The peak for 1000 hertz lies at 60 parts, and the peak for 125 "
            "hertz at 90 parts. Below, a ruler shows the place of the tones 16000, 8000, 4000, 2000, 1000, 500, 250 and 125 hertz, at nearly equal steps.")
def tone_map(c):
    c.view(0, W, 0, H)
    ys = (2.78, 2.08, 1.38)
    foot = 0.62
    c.rounded_rect(X0 - 0.09, ys[2] - 0.30, X0 - 0.02, ys[0] + 0.30, 0.03, fill=FLUID, color="ink", width=0.8)
    say(c, X0 - 0.06, 3.23, "window")
    say(c, X1 + 0.02, 3.23, "far end", pos="left")
    for f, y in zip((8000, 1000, 125), ys, strict=True):
        x = row(c, f, y, f"{f} Hz")
        c.path([(x, y - 0.30), (x, foot + 0.04)], color="ink", width=0.7, dash="dashed")
    c.segment((X0, foot), (X1, foot), color="ink", width=1.2)
    for k, f in enumerate((16000, 8000, 4000, 2000, 1000, 500, 250, 125)):
        x = X0 + place(f) * (X1 - X0)
        c.segment((x, foot - 0.05), (x, foot + 0.05), color="ink", width=1.2)
        say(c, x, foot - 0.18, "16,000" if f == 16000 else str(f))
    say(c, (X0 + X1) / 2, 0.14, "the tone with its peak here, in hertz")
