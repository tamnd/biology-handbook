"""F7, Chapter 8, fig:f7-08-line-that-bends. The absorbance that the instrument shows, with stray light."""

import numpy as np
from _f7_08 import CODE, Chart, inch, lines, say  # noqa: F401
from bhb.figlib import BACK, figure, tint


def shown(a, stray):
    return -np.log10((10.0 ** (-a) + stray) / (1 + stray))


@figure(
    "f7-08-line-that-bends",
    size=(5.0, 3.2),
    alt=(
        "A chart of the absorbance shown against the true absorbance, both from 0 to 4. A dashed straight line goes "
        "up through 4. A curve for stray light of 0.1 percent leaves the line near 2 and flattens near 3. A curve "
        "for 1 percent leaves it near 1 and flattens at 2. A grey band covers the true values from 0.1 to 1."
    ))
def line_that_bends(c):
    inch(c)
    g = Chart(c, (0.4, 0.45), 3.3, 2.4, (0, 4), (0, 4))
    (xa, ya), (xb, yb) = g(0.1, 0), g(1, 4)
    c.rounded_rect(xa, ya, xb, yb, 0.0001, fill=tint("muted", 0.82), color=tint("muted", 0.82), width=0.2, layer=BACK)
    g.axes(range(5), range(5), "true absorbance", "absorbance shown")
    a = np.linspace(0, 4, 90)
    g.curve(a, a, color="ink", width=1.0, dash="dashed")
    g.curve(a, shown(a, 0.001), color="series1", width=1.5)
    g.curve(a, shown(a, 0.01), color="series2", width=1.5, dash="dash dot")
    c.point(g(3, shown(3, 0.01)), color="series2", r=2.6)
    x, _ = g(4.12, 0)
    lines(c, (x + 0.42, g(0, 3.78)[1]), "no stray|light", size="small")
    say(c, x, g(0, shown(4, 0.001))[1], "0.1\\,\\%", pos="right", color="series1")
    say(c, x, g(0, shown(4, 0.01))[1], "1\\,\\%", pos="right", color="series2")
    lines(c, g(0.55, 3.55), "safe|to read", size="small")
