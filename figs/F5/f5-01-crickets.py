"""F5, Chapter 1, fig:f5-01-crickets (05-crickets-that-tell-the-temperature.md). The counts of the Besseys in Lincoln, read
from their printed graph [bessey1898], the rule of Dolbear [dolbear1897] and the rule of the Besseys."""

import csv
import os

from _f5_01 import CODE, Plot, cricket, w  # noqa: F401
from bhb.figlib import figure

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "thermometer-crickets", "extract", "crickets.csv")
W, H = w(1), 3.1


@figure("f5-01-crickets", size=(W, H), aspect="equal",
        alt="Chirps per minute from 0 to 220 against the air temperature from 10 to 30 degrees Celsius. 52 dots rise"
            " from 81 chirps at 12.5 degrees to about 195 at 28 degrees, with one dot at 207. A solid line named"
            " Dolbear, 1897 runs below all the dots. A dashed line named Bessey, 1898 runs through the middle of the"
            " dots, but below 16 degrees most dots lie above it.")
def crickets(c):
    c.view(0, W, 0, H)
    f = Plot(c, (10, 30), (0, 220), (0.5, 0.5, 4.15, 2.65))
    f.axes((10, 15, 20, 25, 30), (0, 50, 100, 150, 200), "temperature of the air in °C", "chirps per minute")
    f.line((10, 30), (40, 184), color="accent", width=1.5)
    f.line((10, 30), (45, 215), color="accent", width=1.5, dash="dashed")
    c.text((4.2, f(0, 184)[1]), "Dolbear, 1897", pos="right")
    c.text((4.2, f(0, 215)[1]), "Bessey, 1898", pos="right")
    with open(DATA, newline="") as h:
        for row in csv.DictReader(h):
            c.point(f(float(row["temperature_c"]), float(row["chirps_per_min"])), color="ink", r=1.5)
    cricket(c, 3.45, 1.02, 0.75)
