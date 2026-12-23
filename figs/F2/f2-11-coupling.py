"""F2, Chapter 11, fig:coupling. An uphill step coupled to the downhill breakdown of ATP."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-11-coupling", size=(w(0.85), 3.0), aspect="auto",
        alt="An energy diagram showing free energy up the side. On the left, a short upward arrow marked adding"
            " phosphate to glucose, delta G plus 13.8 kilojoules per mole, uphill. In the middle, a longer downward"
            " arrow marked breaking ATP, delta G minus 30.5 kilojoules per mole, downhill. On the right, a single"
            " arrow from the start level to a level below it, marked the coupled reaction, net delta G minus 16.7"
            " kilojoules per mole, which runs by itself. A bracket shows that the downhill arrow is longer than the"
            " uphill arrow by the net amount.")
def coupling(c):
    base = 1.7
    sc = 0.035   # units of height per kJ/mol
    # free energy axis
    c.arrow((0.7, 0.4), (0.7, 2.9), color="ink", width=0.8)
    c.text((0.6, 2.9), "free energy", pos="left", size="footnotesize", color="ink")
    # uphill: glucose + phosphate
    xu = 1.7
    c.arrow((xu, base), (xu, base + 13.8 * sc), color="muted", width=1.0)
    c.text((xu, base + 13.8 * sc + 0.4), "add phosphate", pos="center", size="footnotesize", color="ink")
    c.text((xu, base + 13.8 * sc + 0.17), "to glucose", pos="center", size="footnotesize", color="ink")
    c.label((xu + 0.1, base + 7 * sc), r"+13.8", pos="right", size="footnotesize", color="muted")
    # downhill: breaking ATP
    xd = 3.1
    c.arrow((xd, base), (xd, base - 30.5 * sc), color="accent", width=1.0)
    c.text((xd, base - 30.5 * sc - 0.2), "break ATP", pos="center", size="footnotesize", color="ink")
    c.label((xd + 0.1, base - 15 * sc), r"-30.5", pos="right", size="footnotesize", color="accent")
    # net: coupled reaction
    xn = 4.5
    c.arrow((xn, base), (xn, base - 16.7 * sc), color="ink", width=1.1)
    c.text((xn, base - 16.7 * sc - 0.2), "coupled: net -16.7", pos="center", size="footnotesize", color="ink")
    c.text((xn, base - 16.7 * sc - 0.44), "runs by itself", pos="center", size="footnotesize", color="mutedtext")
    c.label((xn + 0.1, base - 8 * sc), r"\Delta G < 0", pos="right", size="footnotesize", color="ink")
    # start level line across
    c.path([(1.2, base), (4.9, base)], color="light", width=0.7)
    c.text((0.95, base), "start", pos="left", size="footnotesize", color="mutedtext")
