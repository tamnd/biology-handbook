"""C1, Chapter 10, fig:motor-or-diffusion (04-moving-things-inside.md). The time to cross a distance by diffusion and
by a motor, on powers of ten. Diffusion wins on the left, the motor on the right, and they swap at the size of an
ordinary cell. Our own chart."""

import math

import numpy as np

from _c1_kit import lines, plot_in
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph
from _c1_10 import WATER, crooked, motor


CODE = "C1"

D = 10.0              # the diffusion constant of a loose protein, um^2/s
V = 1.0               # a motor speed, um/s
CROSS = 2 * D / V     # the crossover distance, L = 2D/v = 20 um
HOUR, DAY, YEAR = 3600.0, 86400.0, 3.1557e7


def log10(x):
    return math.log10(x)


@figure("c1-10-motor-or-diffusion", size=(4.55, 3.3), alt="A log-log chart. Distance runs from 1 micrometre to 1 metre across; time runs up. The diffusion line "
            "rises two steps for each step across; the motor line rises one step for each step across. They cross at "
            "20 micrometres. At 1 metre diffusion reads about 1,600 years and the motor about 12 days. A thin crooked "
            "arrow marks diffusion and a long smooth arrow marks the motor.")
def motor_or_diffusion(c):
    assert CROSS == 20.0
    ends = 1e6 ** 2 / (2 * D), 1e6 / V      # the two times for one metre
    assert ends == (5.0e10, 1.0e6)
    ticks = {"1 s": 0, "1 hour": log10(HOUR), "1 day": log10(DAY), "1 year": log10(YEAR), "1,600 years": log10(ends[0])}
    f = plot_in(c, 4.55, 3.3, (0, 6), (-2, 11), "distance", "time", left=0.86, foot=0.86, right=0.5, xticks=[0, 3, 6],
                yticks=list(ticks.values()), xticklabels=["", "", ""], yticklabels=[""] * 5)
    for words, y in ticks.items():
        c.text(f(0, y), words, pos="left", gap=5)
    for words, x in (("1 µm", 0), ("1 mm", 3), ("1 m", 6)):
        c.text(f(x, -2), words, pos="below", gap=5)

    def diff(x):
        return 2 * x - log10(2 * D)      # t = L^2 / 2D

    def motor(x):
        return x - log10(V)              # t = L / v
    xc = log10(CROSS)
    c.segment(f(xc, -2), f(xc, diff(xc)), color="accent", width=0.8, dash="dashed")
    c.path(f.pts([0, 6], [diff(0), diff(6)]), color=WATER, width=1.5, dash="dashed")
    c.path(f.pts([0, 6], [motor(0), motor(6)]), color="ink", width=1.5)
    c.point(f(xc, diff(xc)), color="accent", r=2.8)
    lines(c, f(xc + 0.12, -0.75), r"20 µm,\\size of a cell", pos="right", align="left", color="accent", gap=1)
    # The two kinds of arrow, each with its line.
    crooked(c, f(1.6, 5.5), f(2.6, 5.5), amp=0.06)
    c.text(f(2.1, 5.75), "diffusion", pos="above", color=WATER, gap=2)
    c.arrow(f(4.3, 2.6), f(5.3, 2.6), color="ink", width=1.4)
    c.text(f(4.8, 2.45), "motor", pos="below", gap=1)
    c.text(f(6, motor(6)), "12 days", pos="right", gap=3)
    # A nerve cell lies along the distance axis: its body at the left, its long axon to the end.
    y = 0.4
    body = [f(xc, 0)[0] - 0.02 + 0.13 * r * np.cos(np.radians(a)) + 1j * (y + 0.13 * r * np.sin(np.radians(a)))
            for a, r in zip(range(0, 360, 20), (0.6, 0.6, 0.7, 1.5, 0.7, 0.7, 1.6, 0.7, 0.7, 1.6, 0.7, 0.7, 1.6, 0.7, 0.7, 1.5, 0.7, 0.6))]
    c.spline([(z.real, z.imag) for z in body], closed=True, fill=tint("muted", 0.7), color="muted", width=0.8)
    end = f(6, 0)[0]
    c.segment((f(xc, 0)[0] + 0.05, y), (end - 0.12, y), color="muted", width=1.3)
    for dy in (-0.08, 0, 0.08):
        c.segment((end - 0.12, y), (end, y + dy), color="muted", width=0.8)
    lines(c, (0.05, y), r"a nerve cell of\\your leg", pos="right", align="left", color="mutedtext", gap=0)
