"""F6, Chapter 7, fig:f6-07-opening-plate (index.md). Two birds of one nest and their two rows."""

from _f6_07 import GLASS, cells, code, egg, pebbles, penguin, rows, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.42
GROUND = 1.22


@figure("f6-07-opening-plate", size=(W, H), aspect="equal",
        alt="Two Adélie penguins with the labels N2A1 and N2A2 stand at a nest of pebbles with one egg. A small "
            "table under them gives flipper 195 mm and mass 3,250 g for N2A1, and NA in both cells for N2A2.")
def opening_plate(c):
    c.view(0, W, 0, H)
    pair = [r for r in rows() if r["Individual ID"] in ("N2A1", "N2A2") and r["Species"].startswith("Adelie")][:2]
    assert [r["Flipper Length (mm)"] for r in pair] == ["195", "NA"] and [r["Body Mass (g)"] for r in pair] == ["3250", "NA"]
    # the far shore, the snow and the ground
    shore = sh.spline([(0.02, GROUND + 0.42), (0.55, GROUND + 0.62), (1.0, GROUND + 0.98), (1.45, GROUND + 0.72), (2.1, GROUND + 0.86), (2.65, GROUND + 1.22), (3.2, GROUND + 0.80), (3.9, GROUND + 0.96), (4.5, GROUND + 0.66), (W - 0.02, GROUND + 0.50)], 8)
    c.polygon([(0.02, GROUND + 0.30), *map(tuple, shore), (W - 0.02, GROUND + 0.30)], fill=GLASS, color=None)
    c.segment((0.02, GROUND + 0.30), (W - 0.02, GROUND + 0.30), color="light", width=0.8)
    land = sh.spline([(0.02, GROUND + 0.02), (1.2, GROUND + 0.07), (2.65, GROUND + 0.06), (4.1, GROUND + 0.07), (W - 0.02, GROUND + 0.02)], 8)
    c.polygon([(0.02, GROUND - 0.10), *map(tuple, land), (W - 0.02, GROUND - 0.10)], fill=tint("ink", 0.82), color=None)
    # the nest, the egg and the birds
    egg(c, 2.645, GROUND + 0.42, 0.25)
    pebbles(c, 2.08, 3.15, GROUND + 0.0, 0.085, layers=3)
    penguin(c, "Adelie", 1.62, GROUND + 0.02, 1.95, k=1.25, fine=True)
    penguin(c, "Adelie", 3.67, GROUND + 0.02, 2.02, k=1.25, fine=True, mirror=True)
    code(c, 0.78, GROUND + 1.62, "N2A1")
    code(c, 4.52, GROUND + 1.62, "N2A2")
    # their rows
    cells(c, 1.02, 0.98, [0.95, 1.15, 1.15], 0.30, [["bird", "flipper", "mass"], ["N2A1", "195 mm", "3250 g"], ["N2A2", "NA", "NA"]], tinted=((2, 1), (2, 2)))
