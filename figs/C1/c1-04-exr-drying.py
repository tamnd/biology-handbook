"""C1, Chapter 4, fig:exr-drying. The drying of a potato slice and an apple slice. The numbers are made up."""

import numpy as np

from bhb.figlib import HALF, figure
from bhb.figlib import physics as ph

CODE = "C1"

# Made up for the exercise: each curve falls from 100 percent of its fresh mass to its dry share and flattens.
FLAT = {"potato": (21.0, 3.0), "apple": (15.0, 4.0)}      # (dry share in percent, the day it is reached)


@figure("c1-04-exr-drying", size=(HALF, 2.2), aspect="auto",
        alt="A graph with time in days across and mass as a share of fresh mass, from 0 to 100 percent, up. Two "
            "curves fall from 100 percent and flatten. The potato curve flattens at about 21 percent on day 3. The "
            "apple curve flattens lower, at about 15 percent, on day 4.")
def exr_drying(c):
    assert FLAT["apple"][0] < FLAT["potato"][0]      # the apple holds more water, so its dry share is lower
    ph.plot_frame(c, 0, 6, 0, 100, x="t", xunit="days", y="w", yunit=r"\%",
                  xticks=[0, 2, 4, 6], yticks=[0, 50, 100])
    t = np.linspace(0, 6, 120)
    for i, (name, (flat, day)) in enumerate(FLAT.items()):
        series = f"series{i + 1}"
        y = flat + (100 - flat) * np.exp(-t * 2.3 / day)
        c.curve(list(zip(t, y)), color=series, dash="solid" if i == 0 else "dashed")
        c.label((5.9, flat), name, pos="above", color=series)
