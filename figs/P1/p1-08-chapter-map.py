"""P1, Chapter 8, fig:p1-08-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

from _p1_08 import HEART, LEAF, STEM, YELLOW, blade, box, chloroplast, flask, gas, head, line, mitochondrion, oval, pot, potato, say, sun, thermometer, w
from _p1_08_lotus import small_lotus
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.88, 3.56), (3.78, W - 0.02)]


def cut_potato(c, x, y):
    potato(c, x - 0.22, y, 0.52, seed="map", angle=10)
    c.polygon(oval(x + 0.32, y, 0.21, 0.16), fill="white", color="ink", width=0.9)
    c.polygon(oval(x + 0.32, y, 0.17, 0.12), fill=YELLOW, color=None)


def warm(c, x, y):
    flask(c, x, y - 0.27, 0.40, 0.46, neck=0.20, seeds=3, size=0.12, seed="map")
    thermometer(c, x + 0.42, y - 0.24, y + 0.24, 0.7)


def behind(c, x, y):
    chloroplast(c, x + 0.24, y, 0.26)
    mitochondrion(c, x - 0.44, y, 0.18)
    gas(c, (x - 0.24, y), (x - 0.04, y))


def equal(c, x, y):
    blade(c, HEART, x - 0.24, y, 0.48, 0)
    gas(c, (x - 0.62, y + 0.10), (x - 0.30, y + 0.10))
    gas(c, (x - 0.30, y - 0.10), (x - 0.62, y - 0.10))


def night(c, x, y):
    box(c, x - 0.62, y - 0.22, x, y + 0.24, fill="white", width=0.7)
    box(c, x, y - 0.22, x + 0.62, y + 0.24, fill=tint("ink", 0.20), width=0.7)
    sun(c, x - 0.31, y + 0.01, 0.09, rays=8)
    c.circle((x + 0.31, y + 0.01), 0.13, fill="white", color=None)
    c.circle((x + 0.37, y + 0.04), 0.12, fill=tint("ink", 0.20), color=None)


def lotus(c, x, y):
    small_lotus(c, x, y - 0.24, 0.43)


def bed(c, x, y):
    box(c, x - 0.60, y - 0.22, x + 0.26, y - 0.08, fill=tint("membrane", 0.45), width=0.8)
    box(c, x - 0.64, y - 0.27, x - 0.58, y + 0.14, fill=tint("membrane", 0.30), width=0.7)
    c.circle((x - 0.44, y + 0.02), 0.085, fill=tint("membrane", 0.75), color="ink", width=0.8)
    c.polygon([(x - 0.34, y - 0.08), (x - 0.30, y + 0.08), (x + 0.22, y + 0.02), (x + 0.26, y - 0.08)], fill=tint("water", 0.62), color="ink", width=0.8)
    pot(c, x + 0.50, y - 0.27, 0.22, 0.18)
    line(c, (x + 0.50, y - 0.10), (x + 0.50, y + 0.06), color=STEM, width=1.6)
    for a in (160, 90, 20):
        blade(c, HEART, x + 0.50, y + 0.02, 0.19, a, fill=LEAF, veins=False)


@figure("p1-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Breath and heat: 1 a cut potato, 2 the warm bean. Gain and loss: 3 behind the daylight, 4 gain equals loss, "
            "5 paying for the night. Two places: 6 a lotus, 7 a bedroom. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Breath and heat", [("1  a cut potato", cut_potato), ("2  the warm bean", warm)]),
              ("Gain and loss", [("3  behind the daylight", behind), ("4  gain equals loss", equal), ("5  paying for the night", night)]),
              ("Two places", [("6  a lotus", lotus), ("7  a bedroom", bed)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
