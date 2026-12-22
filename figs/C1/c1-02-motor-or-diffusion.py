"""C1, Chapter 2, fig:motor-or-diffusion. Diffusion against a motor: which crosses a distance first."""

import numpy as np

from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, FLOW, D_PROTEIN, YEAR, lg, decade_grid, log_line, time_dir  # noqa: F401

V_MOTOR = 1.0     # micrometres per second, kinesin-1 (maday2014 gives 0.5 to 1)
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
YMARK = [(1.0, r"1\,\mathrm{s}"), (3600.0, r"1\,\mathrm{hour}"), (86400.0, r"1\,\mathrm{day}"), (YEAR, r"1\,\mathrm{year}")]


@figure("c1-02-motor-or-diffusion", size=(WIDE, 3.4), aspect="auto",
        alt="A chart with powers of ten on both axes, distance from 1 micrometre to 1 metre and time. The line "
            "for diffusion rises two steps for each step across, the line for a motor rises one. They cross at "
            "20 micrometres. At one metre diffusion reads 1,600 years and the motor 12 days. A drawing of a "
            "nerve cell with its long axon runs along the distance axis.")
def motor_or_diffusion(c):
    assert abs(time_dir(20, D_PROTEIN) - 20) < 1e-9           # the two cross at 20 micrometres, 20 seconds
    assert round(time_dir(1e6, D_PROTEIN) / YEAR) == 1584
    assert round(1e6 / V_MOTOR / 86400) == 12                 # a motor crosses 1 m in 12 days
    y0, y1 = -2.0, lg(1e4 * YEAR)
    f = ph.Frame(c, (0, 6), (y0, y1))
    decade_grid(c, f, XEXP, list(range(-2, 12)))
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB, yticks=[lg(s) for s, _ in YMARK],
           yticklabels=[t for _, t in YMARK], grid=False, over=(0.2, 0.3))
    log_line(c, f, (1.0, time_dir(1, D_PROTEIN)), (1e6, time_dir(1e6, D_PROTEIN)), color=KEY, width=1.4)
    log_line(c, f, (1.0, 1.0 / V_MOTOR), (1e6, 1e6 / V_MOTOR), color=FLOW, width=1.4)
    c.label(f(4.4, lg(time_dir(10 ** 4.4, D_PROTEIN))), "diffusion", pos="above left", color=KEY, math=False)
    c.label(f(4.7, lg(10 ** 4.7 / V_MOTOR)), "motor", pos="below right", color=FLOW, math=False)
    c.point(f(lg(20), lg(20)), color="ink", r=2.0)
    c.label(f(lg(20), lg(20)), r"20\,\mu\mathrm{m},\ 20\,\mathrm{s}", pos="above left", size="footnotesize")
    c.label(f(6, lg(time_dir(1e6, D_PROTEIN))), "1,600 years", pos="above left", color=KEY, size="footnotesize",
            math=False)
    c.label(f(6, lg(1e6 / V_MOTOR)), "12 days", pos="below right", color=FLOW, size="footnotesize", math=False)
    c.label(f(6, y0), "distance", pos="below", gap=20, math=False)
    c.label(f(0, y1), "time", pos="left", gap=12, math=False)
    # a nerve cell drawn along the distance axis: a round soma and a long axon
    yb = y0 - 0.9
    c.polygon([f(0.25, yb), f(0.4, yb + 0.5), f(0.55, yb), f(0.4, yb - 0.5)],
              color="muted", width=0.8, fill="white")
    c.path([f(0.55, yb), f(5.7, yb)], color="muted", width=1.0)
    c.path([f(5.7, yb), f(5.85, yb + 0.1)], color="muted", width=0.8)
    c.path([f(5.7, yb), f(5.85, yb - 0.1)], color="muted", width=0.8)
    c.label(f(3.0, yb), "a nerve cell", pos="below", color="muted", size="footnotesize", math=False)
