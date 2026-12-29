"""E4, Chapter 7, fig:e4-07-sea-floor (04-mud-that-kept-soft-bodies.md). Six animals of the Burgess Shale at one scale,
and the fossil of each. The lengths and the forms come from the pages of the Royal Ontario Museum on the six genera. The
colours, the burrow and the way each animal stands are restored."""

import numpy as np

from _e4_07 import (CODE, DARK, FILM, LIVE, MUD, SEA, SLAB, anomalocaris, curve, hallucigenia, marrella, opabinia, ottoia,  # noqa: F401
                    paint, say, scale_bar, slab, w, wiwaxia)
from bhb.figlib import figure, tint

W, H = w(1), 3.58
CM = 0.126                      # inches for one centimetre in the scene
FLOOR = 1.88
LOW = 1.17                      # the lower edge of the scene


def number(c, x, y, k):
    c.circle((x, y), 0.095, fill="white", color="ink", width=0.7)
    c.text((x, y), "\\textbf{" + str(k) + "}")


NAMES = [("Anomalocaris", "to 25 cm"), ("Opabinia", "to 7 cm"), ("Wiwaxia", "to 5 cm"), ("Hallucigenia", "to 3 cm"), ("Marrella", "to 2.5 cm"), ("Ottoia", "to 15 cm")]


@figure("e4-07-sea-floor", size=(W, H), aspect="equal",
        alt="The upper part shows a sea floor with six numbered animals at one scale: a large one with flaps and two claws, one with a long nozzle, one with a coat of plates and long spines, a small one with legs and pairs of spines, a small arthropod with head spines, and a worm in a burrow. The lower part is a row of six numbered dark slabs with the flat fossil, the name and the length of each.")
def sea_floor(c):
    c.view(0, W, 0, H)
    c.polygon([(0, LOW), (W, LOW), (W, H), (0, H)], fill=SEA, color=None)
    floor = curve([(0, FLOOR), (0.8, FLOOR + 0.03), (1.9, FLOOR - 0.02), (3.1, FLOOR + 0.02), (4.3, FLOOR - 0.01), (W, FLOOR + 0.03)], 10)
    c.polygon(np.vstack([[(0, LOW)], floor, [(W, LOW)]]), fill=MUD, color=None)
    c.path(floor, color="ink", width=1.0)
    tube = curve([(3.36, FLOOR + 0.005), (3.40, 1.58), (3.62, 1.37), (3.90, 1.37), (4.12, 1.58), (4.18, FLOOR - 0.012)], 10)
    c.path(tube, color="ink", width=13.6)
    c.path(tube, color=tint("water", 0.72), width=12.2)
    body = curve([(3.41, 1.62), (3.52, 1.44), (3.74, 1.36), (3.98, 1.42), (4.12, 1.60), (4.18, 1.82), (4.21, 1.98)], 10)
    paint(c, ottoia(body, 0.118), 0, 0, 1, width=0.6)
    paint(c, anomalocaris(), 1.20, 2.88, 25 * CM, 3, width=0.7)
    paint(c, opabinia(), 0.24, 2.10, 7 * CM, 4, width=0.5)
    paint(c, wiwaxia(), 1.66, FLOOR, 5 * CM, width=0.5)
    paint(c, hallucigenia(2015), 2.68, FLOOR + 0.02, 3 * CM, width=0.45)
    paint(c, marrella(), 4.66, FLOOR + 0.16, 2.5 * CM, 6, width=0.45)
    for k, (x, y) in enumerate(((0.62, 3.20), (0.30, 2.48), (1.56, 2.30), (2.62, 2.26), (4.70, 2.26), (3.76, 1.62))):
        number(c, x, y, k + 1)
    scale_bar(c, 0.30, 1.40, 5 * CM, "5 cm")
    parts = [(anomalocaris(), 0.58, -0.30, -0.03, 0), (opabinia(), 0.55, -0.34, -0.03, 0), (wiwaxia(), 0.54, -0.25, -0.22, 0),
             (hallucigenia(2015), 0.56, -0.24, -0.24, 0), (marrella(), 0.50, -0.28, -0.05, 0), (None, 0, 0, 0, 0)]
    step = W / 6
    for k, (one, s, dx, dy, turn) in enumerate(parts):
        x = step * (k + 0.5)
        slab(c, x - 0.40, 0.46, x + 0.40, 1.10, f"fossil{k}", fill=SLAB, rough=0.018, width=0.7)
        if one is None:
            one, s, dx, dy = ottoia(curve([(-0.22, 0.06), (-0.26, -0.08), (-0.08, -0.16), (0.14, -0.10), (0.26, 0.08), (0.22, 0.20)], 10), 0.105), 1, 0, 0
        paint(c, one, x + dx, 0.77 + dy, s, turn, look=FILM, width=0.4)
        number(c, x - 0.31, 1.07, k + 1)
        say(c, x, 0.27, "\\textit{" + NAMES[k][0] + "}")
        say(c, x, 0.10, NAMES[k][1])
