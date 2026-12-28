"""F2, Chapter 15, fig:chapter-map. The five stops of the chapter."""

from _f2_13 import blood_icon
from _f2_15 import CODE, acid, base, w
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure, tint


def mixture(c, color):
    c.polygon([(-0.5, 0.3), (-0.45, -0.7), (0.45, -0.7), (0.5, 0.3)], fill=tint("water", 0.88), color=None)
    c.path([(-0.55, 0.7), (-0.45, -0.7), (0.45, -0.7), (0.55, 0.7)], width=1.2)
    for a, b in ((-0.25, 0.02), (0.15, -0.5)):
        acid(c, a, b, r=0.12)
    for a, b in ((0.22, -0.05), (-0.22, -0.45)):
        base(c, a, b, r=0.12)


def caught(c, color):
    c.circle((-0.68, 0.0), 0.14, fill=tint("energy", 0.35), width=0.9)
    c.arrow((-0.48, 0.0), (0.02, 0.0), color="accent", width=1.5)
    base(c, 0.4, 0, r=0.24)


def equation(c, color):
    c.label((0, 0.28), r"\mathrm{pH}=", color="accent", pos="center")
    c.label((0, -0.3), r"\mathrm{p}K_\mathrm{a}{+}\log", color="accent", pos="center")


def hump(c, color):
    c.polygon([(-0.36, -0.6), (0.36, -0.6), (0.36, 0.65), (-0.36, 0.65)], fill=tint("plastid", 0.7), color=None)
    c.segment((-0.85, -0.6), (0.85, -0.6), width=1.0)
    pts = []
    for i in range(41):
        r = 10 ** ((i - 20) / 9)
        pts.append((-0.8 + 0.04 * i, -0.57 + 4.4 * r / (1 + r) ** 2))
    c.path(pts, color="accent", width=1.4)


@figure("f2-15-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right. What a buffer is, a glass with a weak acid and its conjugate base"
            " drawn as two kinds of particle. How the pair holds the line, an arrow of added acid met by one partner."
            " The Henderson-Hasselbalch equation, the line pH equals pKa plus log of a ratio. Buffer capacity and the"
            " useful range, a curve with a flat top and a marked band. The buffers of the body, a red blood cell"
            " between a lung and a muscle. The last stop is drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"What a\\buffer is", mixture), (r"How the pair\\holds the line", caught), (r"The Henderson-\\Hasselbalch equation", equation),
                  (r"Capacity and\\useful range", hump), (r"The buffers\\of the body", blood_icon)], r=0.4)
