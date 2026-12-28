"""L5, Chapter 7, fig:l5-07-picture-strip (04-the-sound-picture.md). How a sound picture is made, in five steps: the wave of
a whistle that rises from 2.5 to 5.5 kHz in 0.4 s, one short piece, the pitches in it, one column, all columns. The
pitches are worked out from the same whistle; the wave is drawn with fewer swings so that they can be seen."""

import numpy as np

from bhb.figlib import figure, tint
from _l5_07 import GREY, SOFT, w

PANELS = 5
F0, F1, T = 2.5, 5.5, 0.4      # kHz, kHz, s
N, RATE = 512, 32000           # samples in one piece, samples in a second
TOP = 7.0                      # kHz, the top of the drawing


def whistle():
    t = np.arange(int(T * RATE)) / RATE
    f = 1000 * (F0 * t + (F1 - F0) * t**2 / (2 * T))
    edge = np.minimum(1, np.minimum(t, T - t) / 0.05)
    return edge * np.sin(2 * np.pi * f)


def columns(n):
    s = whistle()
    hop = (len(s) - N) // (n - 1)
    win = np.hanning(N)
    f = np.fft.rfftfreq(N, 1 / RATE) / 1000
    return f, np.array([np.abs(np.fft.rfft(win * s[k * hop:k * hop + N])) for k in range(n)])


def wave(n=600):
    """The wave with 5 to 11 swings in 0.4 s in place of 1000 to 2200 in a second."""
    u = np.linspace(0, 1, n)
    return u, np.minimum(1, np.minimum(u, 1 - u) / 0.12) * np.sin(2 * np.pi * (8 * u + 8 * u**2))


def shade(v):
    return tint("ink", float(1 - 0.92 * v))


@figure("l5-07-picture-strip", size=(w(1), 1.75), panels=5,
        alt="Five steps. 1, a wave whose swings get closer: the sound of a rising whistle. 2, a short piece in the middle"
            " of the wave is marked in red. 3, bars for the strength of each pitch, low pitch at the bottom: one bar is"
            " long. 4, the same bars turned into one column of squares, dark where the bar is long. 5, many columns side"
            " by side show a dark line that rises.")
def strip(*p):
    u, y = wave()
    for c in p:
        c.view(0, 1, -0.05, 1.25)
    a, b, d, e, g = p
    for c in (a, b):
        c.path(np.stack([0.02 + 0.96 * u, 0.5 + 0.36 * y], axis=1), color="ink" if c is a else GREY, width=0.8)
    a.text((0.5, 1.08), r"\strut time $\rightarrow$", color="mutedtext")
    m = (u > 0.44) & (u < 0.60)
    b.polygon([(0.44, 0.06), (0.60, 0.06), (0.60, 0.94), (0.44, 0.94)], fill=tint("accent", 0.85), color="accent", width=0.8)
    b.path(np.stack([0.02 + 0.96 * u[m], 0.5 + 0.36 * y[m]], axis=1), color="accent", width=1.3)
    n = 17
    f, s = columns(n)
    s = s / s.max()
    rows = 18
    lo = np.linspace(0, TOP, rows + 1)
    box = np.array([[v[(f >= i) & (f < j)].max() for i, j in zip(lo, lo[1:])] for v in s])
    mid = box[n // 2]
    h = 0.92 / rows
    for i, v in enumerate(mid):
        if v > 0.02:
            d.polygon([(0.24, 0.04 + i * h + 0.012), (0.25 + 0.66 * v, 0.04 + i * h + 0.012), (0.25 + 0.66 * v, 0.04 + (i + 1) * h - 0.012), (0.24, 0.04 + (i + 1) * h - 0.012)],
                      fill="accent" if v > 0.5 else SOFT, color=None)
        e.polygon([(0.42, 0.04 + i * h), (0.58, 0.04 + i * h), (0.58, 0.04 + (i + 1) * h), (0.42, 0.04 + (i + 1) * h)], fill=shade(v), color=None)
    d.segment((0.24, 0.02), (0.24, 0.98), color="muted", width=0.7)
    d.path([(0.12, 0.04), (0.12, 0.98)], color="mutedtext", width=0.7, arrow="->")
    d.text((0.5, 1.08), r"\strut pitch $\uparrow$", color="mutedtext")
    e.path([(0.42, 0.04), (0.58, 0.04), (0.58, 0.96), (0.42, 0.96)], closed=True, color="accent", width=1.0)
    wd = 0.94 / n
    for k in range(n):
        for i, v in enumerate(box[k]):
            if v > 0.03:
                g.polygon([(0.03 + k * wd, 0.04 + i * h), (0.03 + (k + 1) * wd, 0.04 + i * h), (0.03 + (k + 1) * wd, 0.04 + (i + 1) * h), (0.03 + k * wd, 0.04 + (i + 1) * h)],
                          fill=shade(v), color=None)
    k = n // 2
    g.path([(0.03, 0.04), (0.97, 0.04), (0.97, 0.96), (0.03, 0.96)], closed=True, color="muted", width=0.7)
    g.path([(0.03 + k * wd, 0.04), (0.03 + (k + 1) * wd, 0.04), (0.03 + (k + 1) * wd, 0.96), (0.03 + k * wd, 0.96)], closed=True, color="accent", width=1.0)
    for c, t in zip(p, ("the sound", "one piece", "its pitches", "one column", "all columns")):
        c.caption = t
