"""B1, Chapter 7, fig:b1-07-lab-plates (section 3). The five plates of the data set drawn-plates, each colony at its place and in its size."""

import csv
from pathlib import Path

from _b1_07 import FAINT, say, w
from bhb.figlib import figure

W, H = w(1), 3.58
DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "drawn-plates" / "extract" / "colonies.csv"
R = 0.77
INCH = 0.93 * R / 42.4          # 42.4 mm, the edge of the jelly, is 0.93 R on the page
PLACES = {"A": (0.80, 2.79), "B1": (2.645, 2.79), "B2": (4.49, 2.79), "B3": (1.72, 0.98), "C": (3.57, 0.98)}
TUBES = {"A": "-2", "B1": "-3", "B2": "-3", "B3": "-3", "C": "-4"}


@figure("b1-07-lab-plates", size=(W, H), aspect="equal",
        alt="Five round plates with drawn colonies. Plate A, from the tube one hundredth, is crowded with several hundred spots, and many touch. Plates B1, "
            "B2 and B3, from the tube one thousandth, have some dozens of separate spots each. Plate C, from the tube one ten-thousandth, has two spots.")
def lab_plates(c):
    c.view(0, W, 0, H)
    for name, (x, y) in PLACES.items():
        c.circle((x, y), R, fill="white", color="ink", width=1.0)
        c.circle((x, y), 0.93 * R, fill=FAINT, color="muted", width=0.5)
        say(c, x, y - R - 0.12, rf"\textbf{{{name}}}\enspace tube $10^{{{TUBES[name]}}}$")
    with open(DATA, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            x, y = PLACES[row["plate"]]
            c.circle((x + INCH * float(row["x_mm"]), y + INCH * float(row["y_mm"])), INCH * float(row["radius_mm"]), n=24, fill="accent", color="white", width=0.25)
