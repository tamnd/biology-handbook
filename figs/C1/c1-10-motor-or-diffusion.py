"""C1, Chapter 10, fig:motor-or-diffusion (04-moving-things-inside.md). The time to cross a distance by diffusion and
by a motor, on powers of ten. Diffusion wins on the left, the motor on the right, and they swap at the size of an
ordinary cell. Our own chart."""

import math

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

from _c1_10 import crooked

CODE = "C1"

D = 10.0              # the diffusion constant of a loose protein, um^2/s
V = 1.0               # a motor speed, um/s
CROSS = 2 * D / V     # the crossover distance, L = 2D/v = 20 um
HOUR, DAY, YEAR = 3600.0, 86400.0, 3.1557e7


def log10(x):
    return math.log10(x)


@figure("c1-10-motor-or-diffusion", size=(4.5, 3.2), aspect="auto",
        alt="A log-log chart. Distance runs from 1 micrometre to 1 metre across; time runs up. The diffusion line "
            "rises two steps for each step across; the motor line rises one step for each step across. They cross at "
            "20 micrometres. At 1 metre diffusion reads about 1,600 years and the motor about 12 days. A thin crooked "
            "arrow marks diffusion and a long smooth arrow marks the motor.")
def motor_or_diffusion(c):
    assert CROSS == 20.0
    # end values at L = 1 m = 1e6 um
    t_diff_end = (1e6) ** 2 / (2 * D)
    t_motor_end = 1e6 / V
    assert t_diff_end == 5.0e10 and t_motor_end == 1.0e6
    f = ph.Frame(c, (0, 6), (-2, 11))
    yticks = [0, log10(HOUR), log10(DAY), log10(YEAR), log10(t_diff_end)]
    ylabels = [r"1\ \mathrm{s}", r"1\ \mathrm{hour}", r"1\ \mathrm{day}", r"1\ \mathrm{year}", r"1600\ \mathrm{yr}"]
    f.axes("distance", "time", "", "", xticks=[0, 3, 6], yticks=yticks,
           xticklabels=[r"1\ \mu\mathrm{m}", r"1\ \mathrm{mm}", r"1\ \mathrm{m}"], yticklabels=ylabels)
    # the two lines: diffusion rises as the square of the distance, the motor in proportion
    diff = lambda x: 2 * x - log10(2 * D)      # t = L^2 / 2D
    motor = lambda x: x - log10(V)             # t = L / v
    c.path(f.fn(diff, 0, 6), color="ink", width=1.4, dash="dashed")
    c.path(f.fn(motor, 0, 6), color="ink", width=1.4)
    c.text(f(6, diff(6)), "diffusion", pos="left", color="ink")
    c.text(f(6, motor(6)), "motor", pos="left", color="ink")
    c.text(f(5.0, motor(5.0)), "12 days", pos="below", color="ink", size="footnotesize")
    # the crossover at 20 um, the size of an ordinary cell, in the accent
    xc = log10(CROSS)
    c.point(f(xc, diff(xc)), color="accent", r=2.6)
    c.label(f(xc, diff(xc)), r"20\ \mu\mathrm{m}", pos="right", color="accent")
    c.text(f(xc, 9.4), "size of a cell", pos="right", color="accent")
    c.segment(f(xc, diff(xc)), f(xc, 9.2), color="accent", width=0.6, dash="dashed")
    # a nerve cell with a long axon runs along the distance axis (schematic, in the empty lower right)
    yn = -1.6
    c.polygon(f.pts([2.7, 2.78, 2.86, 2.82, 2.74], [yn + 0.28, yn + 0.33, yn + 0.26, yn + 0.12, yn + 0.16]),
              fill="white", color="muted", width=0.8)
    for dx, dy in ((-0.1, 0.33), (-0.14, 0.2), (-0.12, 0.08)):
        c.segment(f(2.74, yn + 0.2), f(2.74 + dx, yn + dy + 0.1), color="muted", width=0.6)
    c.path(f.pts([2.86, 5.5], [yn + 0.2, yn + 0.2]), color="muted", width=0.9)
    for dy in (0.32, 0.2, 0.08):
        c.segment(f(5.5, yn + 0.2), f(5.7, yn + dy), color="muted", width=0.6)
    c.text(f(4.1, yn - 0.05), "nerve cell, with a long axon", pos="below", color="muted", size="footnotesize")
    # the two kinds of arrow as a legend
    crooked(c, f(0.3, 8.6), f(1.1, 9.0), amp=0.12, width=0.9)
    c.text(f(1.2, 8.8), "wander", pos="right", color="ink", size="footnotesize")
    c.arrow(f(0.3, 7.6), f(1.1, 7.6), color="ink", width=1.1)
    c.text(f(1.2, 7.6), "carried", pos="right", color="ink", size="footnotesize")
