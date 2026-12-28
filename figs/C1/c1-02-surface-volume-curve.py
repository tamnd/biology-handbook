"""C1, Chapter 2, fig:surface-volume-curve. Surface over volume falls as the width grows; a flat cell sits above."""

import numpy as np

from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, lg, decade_grid, log_line  # noqa: F401

# width of a ball (micrometres), surface over volume (per micrometre); all on the line S/V = 6/w
ONLINE = [("yeast", 5.0, 1.2), ("cancer cell", 13.9, 0.43), ("human egg", 120.0, 0.05), ("frog egg", 1250.0, 0.0048)]
XEXP = [0, 1, 2, 3]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}"]


@figure("c1-02-surface-volume-curve", size=(WIDE, 3.0), aspect="auto",
        alt="A chart with powers of ten on both axes. Across: the width of a ball from 1 to 1,000 micrometres. "
            "Up: surface over volume. A straight line falls from 6 to 0.006 per micrometre. Points on it mark a "
            "yeast cell, a cancer cell, a human egg and a frog egg. A human red blood cell is drawn as a point "
            "above the line.")
def surface_volume_curve(c):
    for name, w, sv in ONLINE:
        assert abs(6.0 / w - sv) < 0.01
    assert abs(149 / 99 - 1.5) < 0.01 and abs(6.0 / 5.74 - 1.05) < 0.01
    f = ph.Frame(c, (0, lg(2000)), (lg(0.003), lg(6)))
    decade_grid(c, f, XEXP, [-2, -1, 0])
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB, yticks=[-2, -1, 0, lg(6)],
           yticklabels=[r"0.01", r"0.1", r"1", r"6"], grid=False, over=(0.2, 0.25))
    log_line(c, f, (1.0, 6.0), (2000.0, 6.0 / 2000), color="muted", width=1.2)
    for name, w, sv in ONLINE:
        c.point(f(lg(w), lg(sv)), color="ink", r=2.0)
        pos = "below left" if name == "yeast" else "above right"
        c.label(f(lg(w), lg(sv)), name, pos=pos, size="footnotesize", math=False)
    # the human red cell: a flat cell above the line of a ball of the same volume
    c.path([f(lg(5.74), lg(1.05)), f(lg(5.74), lg(1.5))], color=KEY, width=1.0, arrow="->")
    c.point(f(lg(5.74), lg(1.5)), color=KEY, r=2.2)
    c.label(f(lg(5.74), lg(1.5)), "human red cell", pos="above right", color=KEY, size="footnotesize", math=False)
    c.label(f(lg(2000), lg(0.003)), "width of a ball", pos="below", gap=18, math=False)
    c.label(f(0, lg(6)), r"\dfrac{\mathrm{surface}}{\mathrm{volume}}\ \ (\mathrm{per}\ \mu\mathrm{m})",
            pos="above right", gap=2)
