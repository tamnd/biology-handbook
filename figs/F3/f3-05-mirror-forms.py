"""F3, Chapter 5, fig:f3-05-mirror-forms. The two mirror forms of a carbon with hydrogen, fluorine, chlorine and
bromine."""

from _f3_05 import centre, mirror
from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-mirror-forms", size=(4.75, 2.2),
        alt="Two drawings of a carbon bonded to hydrogen, fluorine, chlorine and bromine, one on each side of a"
            " vertical dashed line marked mirror. The chlorine sits on a solid wedge toward the reader and the"
            " bromine on a hashed wedge going back. The right drawing is the mirror image of the left, so the"
            " wedge and the hashed bond swap sides. A red dot marks the stereocentre on each. A note reads no turn"
            " in space lays one on the other.")
def mirror_forms(c):
    inch(c)
    for x, flip in ((1.05, False), (3.55, True)):
        m = Mol(c, (x, 0), "C 0,0; H C 90; F C 200; Cl C -65 >; Br C -15 /", b=0.58, width=1.3, flip=flip)
        centre(m, "C", r=3.2)
    mirror(c, 2.3, -0.6, 0.6)
    c.text((2.3, -0.9), "no turn in space lays one on the other", pos="center", color="muted")
