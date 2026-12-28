"""C1, Chapter 4, fig:exr-drying. The drying of a potato slice and an apple slice. The numbers are made up."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import HALF, figure
from bhb.figlib import physics as ph

CODE = "C1"

# Made up for the exercise: each curve falls from 100 percent of its fresh mass to its dry share and flattens.
FLAT = {"potato": (21.0, 3.0), "apple": (15.0, 4.0)}      # (dry share in percent, the day it is reached)


@figure("c1-04-exr-drying", size=(3.1, 2.3), alt="A graph with time in days across and mass as a share of fresh mass, from 0 to 100 percent, up. Two "
            "curves fall from 100 percent and flatten. The potato curve flattens at about 21 percent on day 3. The "
            "apple curve flattens lower, at about 15 percent, on day 4.")
def exr_drying(c):
    assert FLAT["apple"][0] < FLAT["potato"][0]      # the apple holds more water, so its dry share is lower
    inches(c, 3.1, 2.3)
    f = ph.Frame(c, (0, 6), (0, 105), box=(0.32, 0.42, 2.72, 1.95))
    f.axes(x="", y="w", yunit=r"\%", xticks=[0, 2, 4, 6], yticks=[0, 50, 100], over=0.15)
    c.label((2.96, 0.0), r"t\ (\text{days})", pos="above left", gap=0)
    t = np.linspace(0, 6, 120)
    for i, (name, (flat, day)) in enumerate(FLAT.items()):
        y = flat + (100 - flat) * np.exp(-t * 2.3 / day)
        c.path([f(a, b) for a, b in zip(t, y)], color=f"series{i + 1}", width=1.4, dash="solid" if i == 0 else "dashed")
    c.text(f(5.0, 23), "potato", pos="above", color="series1", gap=5)
    c.text(f(4.6, 18), "apple", pos="below", color="series2", gap=5)
