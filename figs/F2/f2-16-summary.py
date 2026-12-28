"""F2, Chapter 16, fig:summary. The chapter in one picture: electrons lost and gained, the two agents, and the iron
of life."""

from _f2_16 import CODE, electron, haem, hop, w  # noqa: F401
from _f2_kit import lines, panels
from bhb.figlib import figure, tint


def move(c):
    c.circle((-0.4, 0.12), 0.24, fill=tint("energy", 0.5), width=1.0)
    c.circle((0.4, 0.12), 0.24, fill=tint("water", 0.5), width=1.0)
    hop(c, (-0.36, 0.4), (0.36, 0.4), high=0.18)
    electron(c, 0, 0.58, 0.05)
    lines(c, (-0.4, -0.15), r"giver:\\oxidised", pos="below", gap=0)
    lines(c, (0.4, -0.15), r"taker:\\reduced", pos="below", gap=0)


def pull(c):
    c.arrow((-0.55, -0.55), (-0.55, 0.68), width=1.1)
    for y in (-0.36, 0.0, 0.42):
        c.segment((-0.6, y), (-0.5, y), width=1.0)
    c.label((-0.6, 0.0), "0", pos="left", gap=0.6)
    lines(c, (-0.45, 0.46), r"strong\\oxidising agent", pos="right", align="left", gap=0)
    lines(c, (-0.45, -0.42), r"strong\\reducing agent", pos="right", align="left", gap=0)
    c.arrow((-0.36, -0.2), (-0.36, 0.24), color="accent", width=1.2, both=True)
    c.text((-0.3, 0.02), "cell potential", pos="right", color="accent", gap=1)


def metals(c):
    haem(c, -0.36, 0.32, 0.36, tilt=1, iron=0.085, nitrogen=0.045)
    stair = [(-0.02, 0.3), (0.2, 0.3), (0.2, 0.08), (0.4, 0.08), (0.4, -0.14), (0.6, -0.14), (0.6, -0.36), (0.74, -0.36)]
    c.path(stair, width=1.2)
    hop(c, (-0.26, 0.36), (0.1, 0.36), high=0.16, width=1.2)
    for x, y in ((0.13, 0.35), (0.32, 0.13), (0.52, -0.09), (0.69, -0.31)):
        electron(c, x, y, 0.04)


@figure("f2-16-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, electrons move, shows one substance handing an electron to another, with"
            " the giver labelled oxidised and the taker labelled reduced. The middle panel, the pull, shows a"
            " vertical scale of electrode potential with a strong oxidising agent near the top and a strong reducing"
            " agent near the bottom, and an arrow marking the cell potential gap between two of them. The right"
            " panel, the metals of life, shows a haem ring with an iron ion carrying an electron into a falling"
            " staircase labelled food to oxygen.")
def summary(c):
    panels(c, [("electrons move", move, r"both happen\\together"), ("the pull", pull, r"the gap is the\\push"),
               ("the metals of life", metals, r"food to oxygen,\\step by step")], pitch=1.67, high=2.2)
