"""F3, Chapter 5, fig:spot-the-centre. A carbon is a stereocentre only when all four groups differ. On the left the
four groups are different, so the carbon is a stereocentre. On the right two groups are the same, so it is not."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure

STUBS = [(-0.9, 0.55), (0.9, 0.55), (-0.55, -0.85), (0.6, -0.75)]


def carbon(c, ox, groups, centre):
    o = (ox, 0.1)
    for (dx, dy), g in zip(STUBS, groups):
        end = (ox + dx, 0.1 + dy)
        c.segment(o, end, color="ink", width=1.3)
        pos = "above left" if dy > 0 and dx < 0 else "above right" if dy > 0 else \
            "below left" if dx < 0 else "below right"
        c.label(end, g, pos=pos)
    if centre:
        c.circle(o, 0.42, fill=None, color="accent", width=1.2)
    c.label(o, r"\mathrm{C}", pos="center")


@figure("f3-05-spot-the-centre", size=(w(0.95), 2.5),
        alt="Two carbons, each with four bonds. The left carbon joins to four different groups, bromine, chlorine,"
            " fluorine and hydrogen, and a red ring marks it as a stereocentre. The right carbon joins to chlorine,"
            " chlorine, bromine and hydrogen; two of its groups are the same, so it is not a stereocentre and has no"
            " ring. Labels read a stereocentre and not a stereocentre.")
def spot_the_centre(c):
    carbon(c, -1.9, [r"\mathrm{Br}", r"\mathrm{Cl}", r"\mathrm{F}", r"\mathrm{H}"], centre=True)
    carbon(c, 1.9, [r"\mathrm{Cl}", r"\mathrm{Cl}", r"\mathrm{Br}", r"\mathrm{H}"], centre=False)
    c.text((-1.9, -1.55), "a stereocentre", pos="below")
    c.text((1.9, -1.55), "not a stereocentre", pos="below")
