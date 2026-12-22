"""C1, Chapter 2, fig:msd-line. The mean square displacement is a line; the typical distance bends like a root."""

from pathlib import Path

import numpy as np

from bhb.figlib import FULL, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY  # noqa: F401

DATA = Path(__file__).resolve().parents[2] / "sims" / "C1" / "crossing" / "out" / "msd.csv"


@figure("c1-02-msd-line", size=(3.9, 1.9), panels=2, ratios=(2, 1), aspect="auto",
        alt="Mean square displacement against the number of steps, from 0 to 200. The simulated points lie on "
            "a straight line with the slope 1. A second small panel shows the typical distance, which bends "
            "over like a square root.")
def msd_line(a, b):
    t = ph.read_table(str(DATA))
    steps, msd = t["steps"], t["msd_3d"]
    assert abs(msd[-1] - 202.2) < 0.1 and steps[-1] == 200
    assert abs(np.sqrt(200) - 14.1) < 0.1
    fa = ph.Frame(a, (0, 200), (0, 210))
    fa.axes(x=r"\mathrm{steps}\ n", y=r"\langle r^2 \rangle", xticks=[0, 100, 200], yticks=[0, 100, 200],
            grid=True, over=(6, 6))
    fa.curve(lambda n: n, 0, 200, color="muted", width=1.0, label=r"y = n", at=0.6, pos="above left")
    for x, y in zip(steps, msd):
        a.point(fa(x, y), color=KEY, r=1.6)
    fb = ph.Frame(b, (0, 200), (0, 15))
    fb.axes(x=r"\mathrm{steps}\ n", y=r"\sqrt{\langle r^2 \rangle}", xticks=[0, 100, 200], yticks=[0, 5, 10, 14.1],
            yticklabels=[r"0", r"5", r"10", r"14.1"], grid=True, over=(6, 1))
    fb.curve(lambda n: np.sqrt(n), 1, 200, color="muted", width=1.0, label=r"\sqrt{n}", at=0.7, pos="above left")
    for x, y in zip(steps, msd):
        b.point(fb(x, np.sqrt(y)), color=KEY, r=1.4)
