"""C1, Chapter 11, fig:cadherins. Two joins that reach across a gap: the adherens junction, tied to actin, and the
desmosome, tied to keratin. One drawn unit is one nanometre, so the gaps are to scale. A drawing of our own.

Gaps [farquhar1963]: adherens 20 nm, desmosome 24 nm."""

from _c1_11 import ACTIN, KERATIN, MEMBRANE, REACH, membrane_v

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

CODE = "C1"

ADHERENS, DESMOSOME = 20, 24      # the gaps in nanometres [farquhar1963]
assert ADHERENS == 20 and DESMOSOME == 24


@figure("c1-11-cadherins", size=(4.72, 2.6), panels=2,
        alt="Two panels. Left, an adherens junction: rod-shaped cadherins from two cells meet in a 20 nanometre gap, "
            "and inside each cell a round catenin links the cadherin to a bundle of actin along the top. Right, a "
            "desmosome: desmoglein and desmocollin meet in a 24 nanometre gap with a dense line down its middle, and "
            "inside each cell a dense plaque anchors a thick keratin cable that loops into the cell.")
def cadherins(adh, des):
    _adherens(adh)
    _desmosome(des)


def _adherens(c):
    half = ADHERENS / 2
    membrane_v(c, -half - 2.0, -22, 22, t=1.2)
    membrane_v(c, half + 2.0, -22, 22, t=1.2)
    gl, gr = -half, half
    for y in (12, 4, -4, -12):
        c.segment((gl, y), (0, y), color=REACH, width=1.8)
        c.segment((gr, y), (0, y), color=REACH, width=1.8)
        c.circle((gl, y), 1.4, fill=tint(REACH, 0.35), color=REACH)             # catenin, a round linker
        c.circle((gr, y), 1.4, fill=tint(REACH, 0.35), color=REACH)
    c.curve([(-half - 6, 16), (-half - 20, 0), (-half - 6, -16)], color=ACTIN, width=2.6, smooth=True)
    c.curve([(half + 6, 16), (half + 20, 0), (half + 6, -16)], color=ACTIN, width=2.6, smooth=True)
    c.text((0, 24), r"\text{adherens: actin}", pos="above", color="ink")
    c.text((-half - 13, 0), r"\text{actin}", pos="center", color=ACTIN)
    ph.dimension(c, (gl, -20), (gr, -20), r"20\ \mathrm{nm}", offset=-3.0, color="muted")


def _desmosome(c):
    half = DESMOSOME / 2
    membrane_v(c, -half - 2.0, -22, 22, t=1.2)
    membrane_v(c, half + 2.0, -22, 22, t=1.2)
    gl, gr = -half, half
    for y in (12, 4, -4, -12):
        c.segment((gl, y), (-0.8, y), color=REACH, width=1.8)
        c.segment((gr, y), (0.8, y), color=REACH, width=1.8)
    c.segment((0, -16), (0, 16), color="ink", width=1.2, dash="dashed")          # the dense midline
    for x0, s in ((gl - 1.4, -1), (gr + 1.4, 1)):
        c.segment((x0, -16), (x0, 16), color=KERATIN, width=2.6)                 # the dense plaque
        c.curve([(x0 + s * 2, 14), (x0 + s * 16, 0), (x0 + s * 2, -14)], color=KERATIN, width=2.2, smooth=True)
    c.text((0, 24), r"\text{desmosome: keratin}", pos="above", color="ink")
    c.text((gr + 13, 0), r"\text{keratin}", pos="center", color=KERATIN)
    ph.dimension(c, (gl, -20), (gr, -20), r"24\ \mathrm{nm}", offset=-3.0, color="muted")
