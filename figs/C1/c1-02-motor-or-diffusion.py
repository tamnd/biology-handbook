"""C1, Chapter 2, fig:motor-or-diffusion. Diffusion against a motor: which crosses a distance first."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, FLOW, D_PROTEIN, YEAR, lg, decade_grid, log_line, time_dir  # noqa: F401

V_MOTOR = 1.0     # micrometres per second, kinesin-1 (maday2014 gives 0.5 to 1)
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
YMARK = [(1.0, r"1\,\mathrm{s}"), (3600.0, r"1\,\mathrm{hour}"), (86400.0, r"1\,\mathrm{day}"), (YEAR, r"1\,\mathrm{year}")]


@figure("c1-02-motor-or-diffusion", size=(4.5, 3.5), aspect="auto",
        alt="A chart with powers of ten on both axes, distance from 1 micrometre to 1 metre and time. The line "
            "for diffusion rises two steps for each step across, the line for a motor rises one. They cross at "
            "20 micrometres. At one metre diffusion reads 1,600 years and the motor 12 days. A drawing of a "
            "nerve cell with its long axon runs along the distance axis.")
def motor_or_diffusion(c):
    assert abs(time_dir(20, D_PROTEIN) - 20) < 1e-9           # the two cross at 20 micrometres, 20 seconds
    assert round(time_dir(1e6, D_PROTEIN) / YEAR) == 1584
    assert round(1e6 / V_MOTOR / 86400) == 12                 # a motor crosses 1 m in 12 days
    inches(c, 4.5, 3.5)
    y0, y1 = -2.0, 12.0
    f = ph.Frame(c, (0, 6), (y0, y1), box=(0.62, 0.95, 4.1, 3.1))
    decade_grid(c, f, XEXP, list(range(-2, 13)))
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB, yticks=[lg(s) for s, _ in YMARK],
           yticklabels=[t for _, t in YMARK], grid=False, over=(0.18, 0.18))
    log_line(c, f, (1.0, time_dir(1, D_PROTEIN)), (1e6, time_dir(1e6, D_PROTEIN)), color=KEY, width=1.4)
    log_line(c, f, (1.0, 1.0 / V_MOTOR), (1e6, 1e6 / V_MOTOR), color=FLOW, width=1.4)
    c.label(f(3.4, lg(time_dir(10 ** 3.4, D_PROTEIN))), "diffusion", pos="above left", color=KEY, math=False)
    c.label(f(3.8, 3.8), "motor", pos="below right", color=FLOW, math=False)
    p = f(lg(20), lg(20))
    c.point(p, color="ink", r=2.0)
    c.label(p + (-0.1, 0.3), r"20\,\mu\mathrm{m},\ 20\,\mathrm{s}", pos="above", size="footnotesize")
    c.path([p + (-0.02, 0.06), p + (-0.08, 0.3)], color="muted", width=0.5)
    c.label(f(5.75, lg(time_dir(1e6, D_PROTEIN))), "1,600 years", pos="left", color=KEY, size="footnotesize",
            math=False)
    c.label(f(6, lg(1e6 / V_MOTOR)) - (0, 0.06), "12 days", pos="below left", color=FLOW, size="footnotesize", math=False)
    c.text((4.38, 0.52), "distance", pos="above left")
    c.text((0.55, 3.24), "time", pos="left")
    # a nerve cell drawn along the distance axis: a round soma and a long axon
    yb, xa = 0.36, f(0, 0)[0]
    for a in (100, 150, 200, 250):                            # the short branches of the soma
        t = np.radians(a)
        c.path([(xa + 0.1 * np.cos(t), yb + 0.1 * np.sin(t)), (xa + 0.2 * np.cos(t), yb + 0.2 * np.sin(t))],
               color="ink", width=0.8)
    c.path([(xa + 0.1, yb), (4.0, yb)], color="ink", width=1.0)
    c.circle((xa, yb), 0.11, color="ink", width=0.8, fill=tint("energy", 0.55))
    for s in (-1, 1):
        c.path([(4.0, yb), (4.1, yb + 0.07 * s)], color="ink", width=0.8)
    c.text((2.36, yb - 0.02), "a nerve cell", pos="below", color="muted")
