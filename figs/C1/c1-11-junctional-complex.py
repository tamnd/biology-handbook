"""C1, Chapter 11, fig:junctional-complex. Two cells touching along a line, with the joins in order from the top:
seal, adherens belt, desmosome, gap-junction pore, and feet on the mat. One drawn unit is one nanometre, so the
gaps are to scale. A drawing of our own.

Gaps [farquhar1963]: zonula occludens ~0 (the membranes fuse); zonula adhaerens ~20 nm (200 angstrom); macula
adhaerens ~24 nm (240 angstrom). The pore and the feet are from later work."""

from _c1_11 import ACTIN, KERATIN, MATRIX, MEMBRANE, PORE, REACH, SMALL, small_molecule

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

CODE = "C1"

SEAL, ADHERENS, DESMOSOME = 0, 20, 24      # the gaps in nanometres [farquhar1963]
assert ADHERENS == 20 and DESMOSOME == 24 and SEAL == 0

# the inner edge of the right cell membrane, top to bottom, with the gap set by each junction
RIGHT = [(0, 120), (0, 104), (ADHERENS, 98), (ADHERENS, 78), (DESMOSOME, 70), (DESMOSOME, 50),
         (8, 42), (8, 22), (12, 14), (12, 0)]


@figure("c1-11-junctional-complex", size=(4.18, 3.55), aspect="equal",
        alt="Two neighbouring cells touching along a vertical line, drawn so that one unit is one nanometre. From the "
            "top down: a seal where the membranes meet with no gap; a belt of cadherins across a gap of 20 "
            "nanometres; button-like desmosomes across a gap of 24 nanometres, with cables running into each cell; "
            "lower down a gap-junction pore; and at the base, feet on a thin mat. Short double arrows mark the gaps "
            "as 0, 20 and 24 nanometres.")
def junctional_complex(c):
    # the two cell bodies
    c.polygon([(-26, 0), (0, 0), (0, 120), (-26, 120)], fill=tint(MEMBRANE, 0.88), color=None)
    c.polygon(RIGHT + [(26, 0), (26, 120)], fill=tint(MEMBRANE, 0.88), color=None)
    c.segment((0, 0), (0, 120), color=MEMBRANE, width=1.4)       # the left membrane
    c.polyline(RIGHT, color=MEMBRANE, width=1.4)                 # the right membrane
    _seal(c)
    _adherens(c)
    _desmosome(c)
    _pore(c)
    _feet(c)


def _seal(c):
    for i in range(4):
        yy = 116 - i * 2.8
        c.polyline([(-1.0, yy), (0.0, yy + 1.2), (1.0, yy)], color=REACH, width=1.2)
    small_molecule(c, (0.0, 124.0), r=1.4, color="accent")       # a drop of tracer stopped above
    c.text((-26, 110), r"\text{seal}", pos="right", color="ink")
    c.label((2.0, 112), r"0\ \mathrm{nm}", pos="right", color="muted", tick=True)   # the gap is 0 here


def _adherens(c):
    for yy in (94, 88, 82):
        c.segment((0, yy), (ADHERENS / 2, yy), color=REACH, width=1.6)         # cadherins meet in the middle
        c.segment((ADHERENS, yy), (ADHERENS / 2, yy), color=REACH, width=1.6)
    for x in (-1.6, ADHERENS + 1.6):                                           # catenin, a round linker inside
        c.circle((x, 88), 1.2, fill=tint(REACH, 0.35), color=REACH)
    c.polyline([(-16, 98), (-8, 97.2), (-2, 98)], color=ACTIN, width=2.4)      # actin belt along the top inside
    c.polyline([(ADHERENS + 2, 98), (ADHERENS + 8, 97.2), (ADHERENS + 16, 98)], color=ACTIN, width=2.4)
    c.text((-16, 100), r"\text{actin}", pos="above", color=ACTIN)
    ph.dimension(c, (0, 73), (ADHERENS, 73), r"20\ \mathrm{nm}", offset=-3.0, color="accent")
    c.text((-26, 86), r"\text{adherens belt}", pos="right", color="ink")


def _desmosome(c):
    for yy in (66, 60, 54):
        c.segment((0, yy), (DESMOSOME / 2 - 0.6, yy), color=REACH, width=1.6)
        c.segment((DESMOSOME, yy), (DESMOSOME / 2 + 0.6, yy), color=REACH, width=1.6)
    c.segment((DESMOSOME / 2, 52), (DESMOSOME / 2, 68), color="ink", width=1.2, dash="dashed")   # dense midline
    for x0 in (-2, DESMOSOME + 2):
        s = 1 if x0 > 0 else -1
        c.segment((x0, 52), (x0, 68), color=KERATIN, width=2.4)                       # the plaque
        c.curve([(x0 + s * 1, 66), (x0 + s * 10, 60), (x0 + s * 1, 54)], color=KERATIN, width=2.0, smooth=True)
    ph.dimension(c, (0, 48), (DESMOSOME, 48), r"24\ \mathrm{nm}", offset=-3.0, color="accent")
    c.text((-26, 58), r"\text{desmosome}", pos="right", color="ink")


def _pore(c):
    c.rounded_rect(-2, 26, 10, 38, 1.4, fill=tint(PORE, 0.45), color=PORE, width=1.2)
    small_molecule(c, (4, 32), r=1.6, color=SMALL)
    c.text((-26, 32), r"\text{gap-junction pore}", pos="right", color="ink")


def _feet(c):
    c.segment((-24, -2), (24, -2), color=MATRIX, width=2.4)
    for fx in (-6, 16):
        c.polygon([(fx - 3, 2), (fx + 3, 2), (fx + 2, 8), (fx - 2, 8)], fill=tint(REACH, 0.4), color=REACH, width=0.8)
        c.segment((fx, -2), (fx, 2), color=KERATIN, width=2.0)
    c.text((-26, 4), r"\text{mat}", pos="right", color=MATRIX)
