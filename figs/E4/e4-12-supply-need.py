"""E4, Chapter 12, fig:e4-12-supply-need (05-water-without-oxygen.md). Oxygen that fresh water can hold at sea level, in mg/L, from
the table of usgsoxygen2020, and the need of a made-up snail: 2.0 mg/L at 10 degrees, doubled for each ten degrees."""

import numpy as np

from bhb.figlib import figure, tint

T = np.array([5, 10, 15, 20, 25, 30, 35], float)
FULL = np.array([12.77, 11.29, 10.08, 9.09, 8.26, 7.56, 6.95])


def need(t):
    return 2.0 * 2 ** ((t - 10) / 10)


def cross(share):
    """The temperature at which the need meets a share of the full supply, between the points of the table."""
    t = np.linspace(5, 35, 30001)
    return t[np.argmin(np.abs(need(t) - share * np.interp(t, T, FULL)))]


@figure("e4-12-supply-need", size=(4.7, 3.3), aspect="auto",
        alt="A graph with water temperature from 5 to 35 degrees across and dissolved oxygen in milligrams in a litre up. A falling line shows full "
            "water, a dashed line below it 60 percent of that, and a rising curve the need of a made-up snail. It crosses the dashed line between "
            "23 and 24 degrees and the full line a little above 29 degrees.")
def supply_need(c):
    c.view(0.6, 43.5, -2.4, 15.3)
    t = np.linspace(5, 35, 80)
    a, b = cross(0.6), cross(1.0)
    for x, share, k in ((a, 0.6, 0.85), (b, 1.0, 0.7)):
        u = np.linspace(x, 35, 30)
        c.polygon(np.vstack([np.stack([u, need(u)], axis=1), np.stack([u, share * np.interp(u, T, FULL)], axis=1)[::-1]]), fill=tint("energy", k), color=None, width=0)
    c.axes(5, 35, 0, 13, xlabel="", ylabel="", xticks=[5, 10, 15, 20, 25, 30, 35], yticks=[0, 2, 4, 6, 8, 10, 12], origin=(5, 0), over=1.0)
    c.path(np.stack([t, np.interp(t, T, FULL)], axis=1), color="water", width=1.8)
    c.path(np.stack([t, 0.6 * np.interp(t, T, FULL)], axis=1), color="water", width=1.6, dash="dashed")
    c.path(np.stack([t, need(t)], axis=1), color="energy", width=1.8)
    for x, share in ((a, 0.6), (b, 1.0)):
        c.path([(x, 0), (x, need(x))], color="muted", width=0.6, dash="dotted")
        c.point((x, need(x)), color="ink", r=2.4)
    c.text((20, -2.0), "water temperature, °C")
    c.text((1.0, 14.7), "oxygen, mg/L", pos="right")
    c.text((14.5, 11.3), "full water", color="water", pos="right")
    c.text((7, 5.6), "water at 60\\%", color="water", pos="right")
    c.text((35.5, 11.8), "need of", color="energy", pos="right")
    c.text((35.5, 10.7), "the snail", color="energy", pos="right")
    c.text((35.5, 6.75), "too little", pos="right")
    c.text((35.5, 5.6), "for the snail", pos="right")
