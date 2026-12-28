"""A1, Chapter 9, fig:a1-09-heat (section 6). Survival after heat of Ramazzottius varieornatus: the measured means of Neves and others 2020, as the
percentage of animals that moved 48 hours after the heat."""

import numpy as np

from _a1_09 import w
from bhb.figlib import figure

W, H = w(1), 2.95
WET = [(5, 99), (30, 100), (35, 95), (37, 54), (40, 0)]
DAY = [(5, 97), (40, 98.1), (50, 91.1), (60, 92.9), (65, 37.6), (70, 0)]
HOUR = [(5, 89.1), (70, 94.4), (80, 89.0), (82, 78.0), (85, 0), (90, 1.9)]


@figure("a1-09-heat", size=(W, H), aspect="auto",
        alt="A graph with the temperature from 0 to 90 degrees Celsius across and the percentage of animals that moved after 48 hours upwards. Three lines of points. "
            "Active animals, one day: 99 at 5, 100 at 30, 95 at 35, 54 at 37 and 0 at 40 degrees. Dry animals, one day: 97 at 5, 98 at 40, 91 at 50, 93 at 60, 38 at 65 and 0 at 70 degrees. "
            "Dry animals, one hour: 89 at 5, 94 at 70, 89 at 80, 78 at 82, 0 at 85 and 2 at 90 degrees.")
def heat(c):
    c.view(-8, 98, -20, 124)
    c.axes(0, 90, 0, 100, xlabel="", ylabel="", xticks=range(0, 91, 10), yticks=range(0, 101, 20), over=3)
    for pts, color, dash, hollow in ((WET, "series1", "solid", False), (DAY, "series2", "dashed", False), (HOUR, "series3", "dotted", True)):
        c.path(np.array(pts, float), color=color, width=1.5, dash=dash)
        for p in pts:
            c.point(p, color=color, hollow=hollow, r=2.2)
    c.text((45, -15.5), r"\strut temperature (°C)")
    c.text((-7.5, 116), r"\strut moved after 48 hours (\%)", pos="right")
    c.text((36, 22), r"\strut active,", pos="left", color="series1")
    c.text((36, 11), r"\strut one day", pos="left", color="series1")
    c.text((64.5, 22), r"\strut dry,", pos="left", color="series2")
    c.text((64.5, 11), r"\strut one day", pos="left", color="series2")
    c.text((82, 62), r"\strut dry,", pos="left", color="series3")
    c.text((82, 51), r"\strut one hour", pos="left", color="series3")
