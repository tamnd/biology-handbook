"""F2, Chapter 4, fig:chapter-map. The path through the chapter: from one molecule drawn four ways, through
electron pairs that keep apart, to the bent shape of water, to polar molecules, to the drawings that stand for a
shape in space."""

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure


@figure("f2-04-chapter-map", size=(w(0.95), 2.2),
        alt="A path with five stops, left to right, each with a small icon. One, a molecule has a shape: the"
            " formula H2O. Two, electron pairs that keep apart: two balloons tied at a knot. Three, why water is"
            " bent: a wide V. Four, polar molecules: a plus sign and a minus sign. Five, drawings that stand for"
            " space: a wedge. A line joins the five stops.")
def chapter_map(c):
    stops = [
        (0.0, "A molecule\nhas a shape"),
        (2.5, "Electron pairs\nthat keep apart"),
        (5.0, "Why water\nis bent"),
        (7.5, "Polar\nmolecules"),
        (10.0, "Drawings that\nstand for space"),
    ]
    y = 0.0
    c.segment((stops[0][0], y), (stops[-1][0], y), color="muted", width=1.0)
    for x, _ in stops:
        c.circle((x, y), 0.12, fill="accent", color="accent", width=1.0)
    # one small icon above each stop
    c.text((stops[0][0], y + 1.0), r"\mathrm{H_2O}", pos="center", math=True)
    k = (stops[1][0], y + 1.0)
    c.segment((k[0] - 0.5, k[1] - 0.3), (k[0] + 0.5, k[1] + 0.3), color="ink", width=0.8)
    c.circle((k[0] - 0.6, k[1] - 0.38), 0.22, color="ink", width=0.8)
    c.circle((k[0] + 0.6, k[1] + 0.38), 0.22, color="ink", width=0.8)
    v = (stops[2][0], y + 0.75)
    c.segment((v[0] - 0.5, v[1] + 0.5), v, color="ink", width=1.2)
    c.segment((v[0] + 0.5, v[1] + 0.5), v, color="ink", width=1.2)
    c.text((stops[3][0], y + 1.0), r"{+}\,{-}", pos="center", math=True)
    wd = (stops[4][0], y + 0.9)
    c.polygon([(wd[0] - 0.5, wd[1]), (wd[0] + 0.5, wd[1] + 0.18), (wd[0] + 0.5, wd[1] - 0.18)],
              fill="ink", color="ink", width=0.6)
    for x, label in stops:
        for i, line in enumerate(label.split("\n")):
            c.text((x, y - 0.5 - 0.42 * i), line, pos="center")
