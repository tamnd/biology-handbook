"""C1, Chapter 2, fig:crossing-times. The time to diffuse a distance, for oxygen and for a protein."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, D_PROTEIN, D_OXYGEN, YEAR, lg, decade_grid, log_line, time_dir  # noqa: F401

# distance marks (micrometres) and their names
PLACES = [(4.0, r"\textit{E. coli}", -0.04), (14.0, "body\\\\cell", 0.08), (1250.0, "frog\\\\egg", 0), (1.0e6, "nerve\\\\cell", 0)]
# time marks: (seconds, math label)
TIMES = [(1.0, r"1\,\mathrm{s}"), (3600.0, r"1\,\mathrm{hour}"), (86400.0, r"1\,\mathrm{day}"),
         (YEAR, r"1\,\mathrm{year}")]
XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]


@figure("c1-02-crossing-times", size=(4.8, 3.4), aspect="auto",
        alt="A chart with powers of ten on both axes: distance from 1 micrometre to 1 metre, and time from a "
            "ten-thousandth of a second to ten thousand years. Two parallel lines rise two steps for each step "
            "across, one for oxygen and one, higher, for a protein. Marks on the time axis read one second, one "
            "hour, one day and one year. Marks on the distance axis read a bacterium, a body cell, a frog egg "
            "and a nerve cell.")
def crossing_times(c):
    # check the printed times
    assert abs(time_dir(1, D_PROTEIN) - 0.05) < 1e-9
    assert abs(time_dir(10, D_PROTEIN) - 5) < 1e-9
    assert abs(time_dir(1e6, D_PROTEIN) / YEAR - 1584) < 2
    assert abs(time_dir(1, D_OXYGEN) - 0.00025) < 1e-9
    assert abs(time_dir(1e6, D_OXYGEN) / YEAR - 7.9) < 0.1
    inches(c, 4.8, 3.4)
    y0, y1 = -4.0, 12.0
    f = ph.Frame(c, (0, 6), (y0, y1), box=(0.62, 0.5, 4.4, 2.8))
    decade_grid(c, f, XEXP, list(range(-4, 13)))
    f.axes(x="", y="", xticks=XEXP, xticklabels=XLAB,
           yticks=[lg(s) for s, _ in TIMES], yticklabels=[name for _, name in TIMES], grid=False, over=(0.18, 0.18))
    for D, name, col, where, pos in ((D_OXYGEN, "oxygen", "ink", 4.2, "below right"),
                                     (D_PROTEIN, "protein", KEY, 3.9, "above left")):
        log_line(c, f, (1.0, time_dir(1, D)), (1e6, time_dir(1e6, D)), color=col, width=1.4)
        c.label(f(where, lg(time_dir(10 ** where, D))), name, pos=pos, color=col, math=False, gap=3)
    for um, name, dx in PLACES:
        x = lg(um)
        c.path([f(x, y0), f(x, y1)], color="muted", width=0.6, dash="dashed", layer=0)
        lines(c, f(x, y1) + (dx, 0.02), name, pos="above", size="footnotesize")
    c.text((4.68, 0.02), "distance", pos="above left")
    c.text((0.55, 3.0), "time", pos="left")
