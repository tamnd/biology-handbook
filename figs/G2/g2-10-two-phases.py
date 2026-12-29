"""G2, Chapter 10, fig:g2-10-two-phases (section 1). Growth on glucose and lactose. Measured: the pause at 0.6, its length of 20 to 30 minutes,
and the end near 2.3, about 200 minutes after the pause began (Mostovenko and co-workers, 2011). The slopes between them are drawn."""

import numpy as np

from _g2_10 import Plot, inch, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.0
PAUSE, END, LONG = 0.6, 2.3, 25 / 60


def density(t):
    if t <= 0:
        return PAUSE * 2 ** (t / 1.16)
    if t <= LONG:
        return PAUSE
    return min(END, PAUSE * (END / PAUSE) ** ((t - LONG) / (200 / 60 - LONG)))


@figure("g2-10-two-phases", size=(W, H),
        alt="Optical density on an axis in doublings, from 0.1 to 3, against hours from 3 hours before the pause to 4 hours after its start. The line rises straight to 0.6, "
            "stays flat for about half an hour in a shaded band, then rises again and ends flat near 2.3. The first rise is marked glucose, the second lactose.")
def two_phases(c):
    inch(c, W, H)
    f = Plot(c, (0.50, 0.60, 5.02, 2.50), (-3, 4), (0.1, 3), ylog=True)
    a, b = f(0, 0.1), f(LONG, 3)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, fill=tint("muted", 0.80), color=None, layer=BACK)
    f.axes([-3, -2, -1, 0, 1, 2, 3, 4], [0.1, 0.2, 0.4, 0.8, 1.6], "hours from the start of the pause", "optical density",
           xnames=["$-3$", "$-2$", "$-1$", "0", "1", "2", "3", "4"], ynames=["0.1", "0.2", "0.4", "0.8", "1.6"])
    t = np.linspace(-3, 4, 700)
    y = np.log([density(v) for v in t])
    k = np.hanning(31)
    y = np.convolve(np.pad(y, 15, mode="reflect", reflect_type="odd"), k / k.sum(), mode="valid")
    c.path([f(u, np.exp(v)) for u, v in zip(t, y, strict=True)], color="accent", width=1.9)
    say(c, *f(-1.75, 0.40), "glucose is used", pos="center")
    say(c, *f(1.05, 1.75), "lactose is used", pos="center")
    say(c, *f(0.62, 0.42), "pause, 20 to 30 min", pos="right", gap=0)
    c.arrow(f(0.60, 0.43), f(0.26, 0.52), color="muted", width=0.8)
