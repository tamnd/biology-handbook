"""C1, Chapter 11, fig:junctional-complex. Two cells touching along a line, with the joins in order from the top:
seal, adherens belt, desmosome, gap-junction pore, and feet on the mat. One drawn unit is one nanometre, so the
gaps are to scale. A drawing of our own.

Gaps [farquhar1963]: zonula occludens ~0 (the membranes fuse); zonula adhaerens ~20 nm (200 angstrom); macula
adhaerens ~24 nm (240 angstrom). The pore and the feet are from later work."""


import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import physics as ph
from _c1_11 import ACTIN, CELL, KERATIN, MATRIX, MEMBRANE, PORE, REACH, belt, button, cell, foot, lead, mat, pore

CODE = "C1"

SEAL, ADHERENS, DESMOSOME = 0, 20, 24      # the gaps in nanometres [farquhar1963]
assert ADHERENS == 20 and DESMOSOME == 24 and SEAL == 0

# the inner edge of the right cell membrane, top to bottom, with the gap set by each junction
RIGHT = [(0, 120), (0, 104), (ADHERENS, 98), (ADHERENS, 78), (DESMOSOME, 70), (DESMOSOME, 50),
         (8, 42), (8, 22), (12, 14), (12, 0)]


@figure("c1-11-junctional-complex", size=(4.25, 3.5), aspect="equal",
        alt="Two neighbouring cells touching along a vertical line, drawn so that one unit is one nanometre. From the "
            "top down: a seal where the membranes meet with no gap; a belt of cadherins across a gap of 20 "
            "nanometres; button-like desmosomes across a gap of 24 nanometres, with cables running into each cell; "
            "lower down a gap-junction pore; and at the base, feet on a thin mat. Short double arrows mark the gaps "
            "as 0, 20 and 24 nanometres.")
def junctional_complex(c):
    inches(c, 4.25, 3.5)
    s, m = 0.02, 2.05                  # inches for one nanometre of the gap; the middle between the cells
    half = [(3.3, 0.26), (3.2, 0.0), (2.86, 0.0), (2.68, 10 * s), (2.2, 10 * s), (2.08, 12 * s), (1.32, 12 * s), (1.12, 1.6 * s), (0.86, 1.6 * s),
            (0.68, 9 * s), (0.42, 9 * s)]
    mat(c, 0.95, 3.15, 0.14, 0.3)
    for way in (-1, 1):
        edge = [(m + way * w, y) for y, w in half]
        far = m + way * 1.0
        c.path(edge + [(far, 0.42), (far, 3.3)], color=None, fill=CELL, closed=True)
        c.polyline(edge, color=MEMBRANE, width=1.8)
        c.segment((far, 0.42), edge[-1], color=MEMBRANE, width=1.8)
        c.segment((far, 3.3), edge[0], color=MEMBRANE, width=1.8)
        foot(c, m + way * 0.62, 0.45, 0.2)
    for y in np.arange(2.9, 3.2, 0.07):
        for way in (-1, 1):
            c.circle((m + way * 0.032, y), 0.032, fill=tint(REACH, 0.35), color=REACH, width=0.7)
    c.polygon(shape.place(shape.blob(0.045, 0.045), (m, 3.3)), fill=tint(PORE, 0.3), color=PORE, width=0.8)
    belt(c, m - 10 * s, m + 10 * s, 2.3, 2.6, 3)
    button(c, m - 12 * s, m + 12 * s, 1.87, high=0.3, n=3)
    button(c, m - 12 * s, m + 12 * s, 1.49, high=0.24, n=2)
    pore(c, m - 1.6 * s, m + 1.6 * s, 0.99, high=0.16, past=0.13, molecule=0.022)
    for y, words, q, col in ((3.05, "tight junction", m - 0.07, REACH), (2.45, "adherens belt", m - 0.35, REACH), (1.87, "desmosome", m - 0.33, KERATIN),
                             (0.99, "gap junction", m - 0.17, PORE)):
        lead(c, (0.92, y), (q, y))
        c.text((0.9, y), words, pos="left", color=col, gap=0)
    lead(c, (0.92, 0.6), (m - 0.74, 0.5))
    c.text((0.9, 0.6), "feet", pos="left", color=KERATIN, gap=0)
    c.text((0.9, 0.2), "mat", pos="left", color=MATRIX, gap=1)
    lead(c, (3.2, 2.75), (m + 0.33, 2.6))
    c.text((3.22, 2.75), "actin", pos="right", color=ACTIN, gap=0)
    lead(c, (3.2, 1.62), (m + 0.5, 1.56))
    c.text((3.22, 1.62), "keratin", pos="right", color=KERATIN, gap=0)
    for y, w, words, to in ((3.05, 0, "no gap", 3.05), (2.24, 10 * s, "20 nm", 2.24), (1.68, 12 * s, "24 nm", 1.95)):
        if w:
            c.arrow((m - w, y), (m + w, y), color="accent", width=1.0, both=True)
        lead(c, (3.2, to), (m + max(w, 0.07), y))
        c.text((3.22, to), words, pos="right", color="accent", gap=0)
