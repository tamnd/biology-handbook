"""B1, Chapter 6, fig:b1-06-five-temperatures (section 4). One strain of E. coli at five temperatures on a doubling axis."""

import numpy as np

from _b1_06 import CODE, runs, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.4
STEPS = [0.025, 0.05, 0.1, 0.2, 0.4, 0.8]
STYLE = {31: ("series1", "solid"), 33: ("series2", "dashed"), 37: ("series3", "solid"), 41: ("series4", "dashed"), 45: ("series5", "solid")}
UP = {31: 0.02, 33: 0.07, 37: -0.03, 41: -0.02, 45: 0.0}


@figure("b1-06-five-temperatures", size=(W, H), aspect="equal",
        alt="A chart with time from 0 to 24 hours across and cloudiness on a doubling axis from 0.025 to 0.8 up. Five curves for 31, 33, 37, 41 and 45 degrees "
            "start near 0.03 to 0.04. In the first two hours the curves for 41 and 45 degrees rise most steeply, and the curve for 31 degrees rises least. After "
            "some hours the order turns round: at 24 hours the curve for 31 degrees is highest at 0.74, then 33 degrees at 0.58, 37 degrees at 0.55, 41 degrees at "
            "0.43 and 45 degrees at 0.32.")
def five(c):
    c.view(0, W, 0, H)
    data = runs(STYLE)
    f = ph.Frame(c, (0, 24), (np.log2(0.025), np.log2(0.8)), box=(0.50, 0.50, W - 0.62, 3.05))
    f.axes(x="", y="", xticks=range(0, 25, 4), yticks=[np.log2(s) for s in STEPS], yticklabels=[str(s) for s in STEPS], over=0.06)
    say(c, 0.02, H - 0.10, "cloudiness", pos="right")
    say(c, W - 0.62, 0.12, "hours", pos="left")
    for t, (color, dash) in STYLE.items():
        h, d = data[t]
        c.path(f.pts(h, np.log2(d)), color=color, width=1.6, dash=dash)
        e = f(24, np.log2(d[-1]))
        c.text((e[0] + 0.06, e[1] + UP[t]), f"{t} °C", pos="right", color=color)
    ends = [round(float(data[t][1][-1]), 2) for t in STYLE]
    assert ends == [0.74, 0.58, 0.55, 0.43, 0.33] or ends == [0.74, 0.58, 0.55, 0.43, 0.32], ends
