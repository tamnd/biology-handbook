"""F2, Chapter 11, fig:coupling. An uphill step coupled to the downhill breakdown of ATP."""

from _f2_11 import CODE, level, w
from _f2_kit import lines
from bhb.figlib import figure

KJ = 0.055            # inches for one kilojoule per mole
UP, DOWN, NET = 13.8 * KJ, -30.5 * KJ, -16.7 * KJ


@figure("f2-11-coupling", size=(w(0.85), 3.0),
        alt="An energy diagram showing free energy up the side. On the left, a short upward arrow marked adding"
            " phosphate to glucose, delta G plus 13.8 kilojoules per mole, uphill. In the middle, a longer downward"
            " arrow marked breaking ATP, delta G minus 30.5 kilojoules per mole, downhill. On the right, a single"
            " arrow from the start level to a level below it, marked the coupled reaction, net delta G minus 16.7"
            " kilojoules per mole, which runs by itself. A bracket shows that the downhill arrow is longer than the"
            " uphill arrow by the net amount.")
def coupling(c):
    c.arrow((0, DOWN - 0.1), (0, UP + 0.3), width=0.9)
    c.text((0, UP + 0.33), "free energy", pos="above")
    level(c, 0.03, 4.3, 0, color="muted", width=0.8)
    c.text((4.3, 0.0), "start", pos="above left", color="muted")
    c.arrow((0.35, 0), (0.35, UP), width=1.5)
    lines(c, (0.44, UP / 2 + 0.03), r"add phosphate to glucose:\\$+13.8$ kJ/mol, uphill", pos="right", align="left")
    c.arrow((1.75, 0), (1.75, DOWN), color="accent", width=1.5)
    lines(c, (1.67, DOWN * 0.62), r"break ATP:\\$-30.5$ kJ/mol,\\downhill", pos="left", align="right", color="accent")
    level(c, 1.6, 1.98, -UP, color="muted", dash="dashed", width=0.8)
    c.brace((1.86, -UP), (1.86, DOWN))
    lines(c, (2.02, (DOWN - UP) / 2), r"longer than the\\uphill arrow\\by 16.7", pos="right", align="left")
    c.arrow((3.15, 0), (3.15, NET), color="energy", width=1.5)
    lines(c, (3.23, NET / 2), r"coupled, net:\\$-16.7$ kJ/mol,\\runs by itself", pos="right", align="left", color="energy")
