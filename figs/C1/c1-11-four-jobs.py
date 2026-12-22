"""C1, Chapter 11, fig:four-jobs. Four jobs, four joins: hold, seal, share and anchor, one small panel each. A
drawing of our own, not to scale."""

from _c1_11 import MATRIX, MEMBRANE, PORE, REACH, SMALL, membrane_v, small_molecule

from bhb.figlib import figure, tint

CODE = "C1"


@figure("c1-11-four-jobs", size=(4.98, 1.95), panels=4,
        alt="Four small panels. Hold: two cells pulled apart by arrows, held by a row of rivets between them. Seal: "
            "two cells with the top of the gap closed by a zip, and a drop stopped above it. Share: two cells with a "
            "short tube joining their insides and a small molecule passing through. Anchor: one cell with a foot on a "
            "thin mat. Each panel names its junction.")
def four_jobs(hold, seal, share, anchor):
    _hold(hold)
    _seal(seal)
    _share(share)
    _anchor(anchor)
    for p, name in ((hold, "adherens junction"), (seal, "tight junction"),
                    (share, "gap junction"), (anchor, "hemidesmosome")):
        p.text((0.0, -3.4), rf"\text{{{name}}}", pos="center", color="mutedtext")


def _two_cells(c):
    gl, _ = membrane_v(c, -1.4, -2.6, 2.6)
    _, gr = membrane_v(c, 1.4, -2.6, 2.6)
    return gl, gr


def _hold(c):
    gl, gr = _two_cells(c)
    for y in (1.0, 0.0, -1.0):
        c.segment((gl, y), (-0.1, y), color=REACH, width=1.8)
        c.segment((gr, y), (0.1, y), color=REACH, width=1.8)
    c.arrow((-2.8, 0.0), (-4.0, 0.0), color="ink", width=1.2)
    c.arrow((2.8, 0.0), (4.0, 0.0), color="ink", width=1.2)
    c.text((0.0, 2.9), r"\text{hold}", pos="above", color="ink")


def _seal(c):
    gl, gr = _two_cells(c)
    for i in range(4):
        yy = 2.0 - i * 0.7
        c.polyline([(gl, yy), (0.0, yy + 0.35), (gr, yy)], color=REACH, width=1.3)
        c.polyline([(gl, yy + 0.35), (0.0, yy), (gr, yy + 0.35)], color=REACH, width=1.3)
    small_molecule(c, (0.0, 3.2), r=0.42, color="accent")
    c.text((0.0, 2.9), r"\text{seal}", pos="above", color="ink")


def _share(c):
    gl, gr = _two_cells(c)
    c.rounded_rect(gl - 0.3, -0.7, gr + 0.3, 0.7, 0.4, fill=tint(PORE, 0.45), color=PORE, width=1.2)
    small_molecule(c, (0.0, 0.0), r=0.4, color=SMALL)
    c.arrow((-3.6, 0.0), (gl - 0.4, 0.0), color=SMALL, width=1.1)
    c.text((0.0, 2.9), r"\text{share}", pos="above", color="ink")


def _anchor(c):
    membrane_v(c, 0.0, -2.0, 2.6)
    c.segment((-3.0, -2.4), (3.0, -2.4), color=MATRIX, width=2.2)
    c.segment((0.0, -2.0), (0.0, -2.4), color="plastid", width=2.0)
    c.polygon([(-1.0, -2.0), (1.0, -2.0), (0.6, -1.0), (-0.6, -1.0)], fill=tint(REACH, 0.4), color=REACH, width=0.8)
    c.text((0.0, 2.9), r"\text{anchor}", pos="above", color="ink")
