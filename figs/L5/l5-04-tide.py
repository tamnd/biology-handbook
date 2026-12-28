"""L5, Chapter 4, fig:l5-04-tide (03-the-tide.md). Two kinds of tide over 48 hours, from cosine curves with the lengths of the
lunar day: 24 h 50 min and half of it. Drawn, not measured."""

import numpy as np

from _l5_04 import SKY, w
from bhb.figlib import figure, tint

DAY = 24 + 50 / 60
GAP = 11.0


@figure("l5-04-tide", size=(w(1), 2.5), aspect="auto",
        alt="Two panels with the height of the sea over 48 hours. (a) Two rises a day: a wave with four high waters. Red"
            " numbers on the first fall: 1, arrive while the water falls; 2, look round at the lowest water; 3, be on the way"
            " back when it turns. (b) One rise a day: a wave with two high waters, and a double arrow between them marks 24"
            " hours and 50 minutes.")
def tide(c):
    c.view(-3, 48 * 2 + GAP + 2, -2.15, 2.0)
    t = np.linspace(0, 48, 240)
    for k, (first, period, name) in enumerate([(2.5, DAY / 2, "(a)~two rises a day"), (9.0, DAY, "(b)~one rise a day")]):
        x0 = k * (48 + GAP)
        h = np.cos(2 * np.pi * (t - first) / period)
        c.polygon([(x0, -1.25), *zip(x0 + t, h), (x0 + 48, -1.25)], fill=tint(SKY, 0.72), color=None)
        c.path(np.stack([x0 + t, h], axis=1), color=tint(SKY, 0.0), width=1.5)
        c.segment((x0, -1.25), (x0 + 48, -1.25), color="ink", width=0.8)
        for hour in range(0, 49, 12):
            c.segment((x0 + hour, -1.25), (x0 + hour, -1.32), color="ink", width=0.8)
            c.text((x0 + hour, -1.47), rf"\strut {hour}" + ("~h" if hour == 48 else ""))
        c.text((x0 + 24, -1.92), r"\strut " + name)
        if k == 0:
            for n, at in ((1, 6.9), (2, 8.72), (3, 10.6)):
                y = float(np.cos(2 * np.pi * (at - first) / period))
                c.point((at, y), r=2.4, color="accent")
                c.text((at + (-1.6 if n == 1 else 1.9 if n == 3 else 0), y + (0.27 if n == 2 else 0.12)), rf"\strut {n}", color="accent")
        else:
            a, b = x0 + first, x0 + first + DAY
            for x in (a, b):
                c.segment((x, 1.0), (x, 1.42), color="ink", width=0.7, dash="dashed")
            c.path([(a, 1.32), (b, 1.32)], color="ink", width=0.9, arrow="<->")
            c.text(((a + b) / 2, 1.62), r"\strut 24~h 50~min")
