"""C1, Chapter 2, fig:lab-bulbs. The mean cell length of five small and five large onions. Simulated data."""

import numpy as np

from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY  # noqa: F401

# the mean cell length (micrometres) of each onion, from simlab.py (seed 20270102), beside this program
SMALL = [360, 240, 287, 293, 270]
LARGE = [257, 270, 317, 377, 243]


@figure("c1-02-lab-bulbs", size=(3.9, 2.57), aspect="auto",
        alt="Two columns of points, five small onions and five large ones, between 240 and 380 micrometres. A "
            "bar marks the mean of each column with its standard error. The bars overlap almost completely.")
def lab_bulbs(c):
    assert round(np.mean(SMALL)) == 290 and round(np.mean(LARGE)) == 293
    assert round(np.std(SMALL, ddof=1) / np.sqrt(5)) == 20
    assert round(np.std(LARGE, ddof=1) / np.sqrt(5)) == 24
    f = ph.Frame(c, (0.3, 2.7), (200, 400))
    f.axes(x="", y=r"\mathrm{mean\ cell\ length}\ (\mu\mathrm{m})", xticks=[1, 2],
           xticklabels=[r"\mathrm{small}", r"\mathrm{large}"], yticks=[200, 250, 300, 350, 400], grid=True,
           over=(0.1, 8))
    rng = np.random.default_rng(1)
    for x, data in ((1, SMALL), (2, LARGE)):
        for v in data:
            c.point(f(x + rng.uniform(-0.12, 0.12), v), color="muted", r=1.8, hollow=True)
        m = np.mean(data)
        se = np.std(data, ddof=1) / np.sqrt(len(data))
        f.errorbars([x + 0.26], [m], yerr=[se], color=KEY)
    c.text(f(2.5, 370), "simulated", pos="left", color="muted", size="footnotesize")
