"""F2, Chapter 4, fig:chapter-map. The path through the chapter: from one molecule drawn four ways, through
electron pairs that keep apart, to the bent shape of water, to polar molecules, to the drawings that stand for a
shape in space."""

from _f2_04 import w
from _f2_kit import chapter_map as stops
from bhb.figlib import figure


def formula(c, color):
    c.text((0, 0), r"\mathrm{H_2O}", math=True)


def pairs(c, color):
    c.segment((-0.36, -0.36), (0.36, 0.36), width=0.9)
    for s in (-1, 1):
        c.circle((0.55 * s, 0.55 * s), 0.27, width=0.9)


def vee(c, color):
    c.path([(-0.75, -0.3), (0, 0.3), (0.75, -0.3)], width=1.4)


def poles(c, color):
    c.circle((0, 0), 0.75, width=0.9)
    c.text((-0.36, 0), "+", math=True)
    c.text((0.36, 0), "-", math=True)


def wedge(c, color):
    c.polygon([(-0.75, 0), (0.7, 0.24), (0.7, -0.24)], fill="ink", color="ink", width=0.6)


@figure("f2-04-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right, each with a small icon. One, a molecule has a shape: the"
            " formula H2O. Two, electron pairs that keep apart: two balloons tied at a knot. Three, why water is"
            " bent: a wide V. Four, polar molecules: a plus sign and a minus sign. Five, drawings that stand for"
            " space: a wedge. A line joins the five stops.")
def chapter_map(c):
    stops(c, [(r"A molecule\\has a shape", formula), (r"Electron pairs\\that keep apart", pairs),
              (r"Why water\\is bent", vee), (r"Polar\\molecules", poles),
              (r"Drawings that\\stand for space", wedge)], r=0.4)
