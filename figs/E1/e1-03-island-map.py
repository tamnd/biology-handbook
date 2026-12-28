"""E1, Chapter 3, fig:e1-03-island-map. The main islands of Hawaii with the ages of their volcanoes (sherrod2021).
The outlines are simplified by hand from the positions of capes and bays; the distances are to scale at 20.5 degrees north.
"""

import math

from _e1_03 import w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
KM = 111.2
LON0, LAT0 = -160.45, 18.60
SC = 0.76                                          # inches for one degree of latitude
COS = math.cos(math.radians(20.5))


def xy(lat, lon):
    return (0.25 + (lon - LON0) * COS * SC, 0.05 + (lat - LAT0) * SC)


def disc(lat, lon, a, b, turn=0.0):
    t = math.radians(turn)
    pts = []
    for k in range(10):
        u, v = a * math.cos(k * math.pi / 5), b * math.sin(k * math.pi / 5)
        pts.append((lat + u * math.sin(t) + v * math.cos(t), lon + (u * math.cos(t) - v * math.sin(t)) / 0.937))
    return pts


ISLANDS = {
    "kauai": disc(22.06, -159.53, 0.25, 0.18),
    "niihau": disc(21.90, -160.15, 0.13, 0.05, 50),
    "oahu": [(21.575, -158.28), (21.60, -158.10), (21.71, -157.98), (21.55, -157.84), (21.46, -157.72), (21.31, -157.65),
             (21.255, -157.81), (21.31, -157.95), (21.297, -158.107), (21.44, -158.19)],
    "molokai": [(21.22, -157.25), (21.10, -157.31), (21.085, -157.02), (21.05, -156.85), (21.16, -156.71), (21.18, -156.85),
                (21.21, -156.98), (21.17, -157.08)],
    "lanai": disc(20.83, -156.92, 0.12, 0.09, -40),
    "kahoolawe": disc(20.55, -156.61, 0.085, 0.05, 20),
    "maui": [(21.03, -156.60), (20.93, -156.69), (20.80, -156.62), (20.79, -156.50), (20.68, -156.44), (20.58, -156.41),
             (20.63, -156.13), (20.75, -155.98), (20.83, -156.10), (20.945, -156.32), (20.90, -156.46), (20.98, -156.53)],
    "hawaii": [(20.27, -155.85), (20.04, -155.83), (19.86, -155.92), (19.73, -156.06), (19.47, -155.93), (19.10, -155.90),
               (18.91, -155.68), (19.13, -155.50), (19.27, -155.25), (19.35, -154.97), (19.52, -154.81), (19.73, -155.00),
               (19.86, -155.10), (20.12, -155.59)],
}


@figure("e1-03-island-map", size=(W, H), aspect="equal",
        alt="A map of the main Hawaiian islands in a chain from the north west to the south east. Kauai is at the upper left "
            "with the age about 5 million years, then Oahu with about 4, then Molokai with about 2 and Maui with 1 to 2, "
            "and the large island Hawaii at the lower right with less than 1. An arrow along the chain reads younger. "
            "A bar shows 100 kilometres, and an arrow to the right edge says that America is more than 3500 kilometres away.")
def island_map(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=tint("series1", 0.93), color=None, width=0)
    for pts in ISLANDS.values():
        c.spline([xy(*p) for p in pts], color="series3", width=0.9, closed=True, fill=tint("series3", 0.55))

    def lab(x, y, name, age):
        c.text((x, y), rf"\textbf{{{name}}}", pos="center")
        c.text((x, y - 0.17), age, pos="center")

    x, y = xy(22.06, -159.53)
    lab(x, y - 0.36, "Kauaʻi", "about 5")
    x, y = xy(21.48, -157.95)
    lab(x + 0.12, y + 0.46, "Oʻahu", "about 4")
    x, y = xy(21.15, -157.0)
    lab(x + 0.22, y + 0.38, "Molokaʻi", "about 2")
    x, y = xy(20.80, -156.3)
    lab(x + 0.52, y + 0.32, "Maui", "1 to 2")
    x, y = xy(19.6, -155.5)
    lab(x + 0.09, y + 0.08, "Hawaiʻi", "less than 1")
    c.arrow(xy(21.05, -159.0), xy(19.75, -156.55), color="ink", width=1.1)
    p = xy(20.02, -158.35)
    c.text((p[0], p[1]), "younger islands", pos="center")
    # scale and note
    L = 100 / KM * SC
    c.segment((0.15, 0.22), (0.15 + L, 0.22), color="ink", width=1.4)
    for x in (0.15, 0.15 + L):
        c.segment((x, 0.17), (x, 0.27), color="ink", width=1.0)
    c.text((0.15 + L + 0.06, 0.22), "100 km", pos="right")
    c.text((0.13, 0.78), "age of the volcanoes", pos="right")
    c.text((0.13, 0.61), "in million years", pos="right")
    c.text((W - 0.46, H - 0.14), "to America", pos="left")
    c.arrow((W - 0.40, H - 0.14), (W - 0.06, H - 0.14), color="ink", width=1.0)
