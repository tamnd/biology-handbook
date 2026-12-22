"""C1, Chapter 11, fig:summary-four-joins. The whole chapter on one pair of cells: every join in its place, top to
bottom, each marked with its one job. A drawing of our own, not to scale."""

from _c1_11 import ACTIN, KERATIN, MATRIX, MEMBRANE, PORE, REACH, SMALL, small_molecule

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"


@figure("c1-11-summary-four-joins", size=(4.98, 3.5), aspect="equal",
        alt="Two cells of a sheet drawn large, with all the joins of the chapter in their places from the top down: a "
            "tight-junction seal, an adherens belt, desmosome buttons with keratin, a gap-junction pore, and at the "
            "base the integrins and a hemidesmosome on the basement membrane. Each is marked with its one job: seal, "
            "hold, hold, share, anchor.")
def summary_four_joins(c):
    xl, xr, mid = 2.0, 30.0, 16.0
    top, base = 42.0, 4.0
    g0, g1 = mid - 1.0, mid + 1.0
    for x0, x1 in ((xl, g0), (g1, xr)):
        c.rounded_rect(x0, base, x1, top, 1.4, fill=tint(MEMBRANE, 0.86), color=MEMBRANE, width=1.0)

    def job(y, word):
        c.text((xr + 1.0, y), rf"\text{{{word}}}", pos="right", color="ink")

    # seal
    for i in range(4):
        yy = top - 2.0 - i * 1.3
        c.polyline([(g0, yy), (mid, yy + 0.6), (g1, yy)], color=REACH, width=1.3)
        c.polyline([(g0, yy + 0.65), (mid, yy), (g1, yy + 0.65)], color=REACH, width=1.3)
    small_molecule(c, (mid, top - 0.3), r=0.7, color="accent")
    job(top - 4.0, "seal")
    # adherens belt: cadherins tied to actin
    for yy in (top - 10.0, top - 11.6):
        c.segment((g0, yy), (mid, yy), color=REACH, width=1.6)
        c.segment((g1, yy), (mid, yy), color=REACH, width=1.6)
    c.curve([(xl + 1.2, top - 9.0), (mid - 3.0, top - 10.8), (xl + 1.2, top - 12.6)], color=ACTIN, width=1.8,
            smooth=True)
    c.text((xl + 1.0, top - 7.6), r"\text{actin}", pos="right", color=ACTIN)
    job(top - 10.8, "hold")
    # desmosome buttons: keratin
    for yy in (top - 18.0, top - 19.6):
        c.segment((g0, yy), (mid - 0.4, yy), color=REACH, width=1.8)
        c.segment((g1, yy), (mid + 0.4, yy), color=REACH, width=1.8)
    c.segment((mid, top - 20.6), (mid, top - 17.0), color="ink", width=1.0, dash="dashed")
    c.curve([(xl + 1.4, top - 16.4), (mid - 5.0, top - 18.8), (xl + 1.4, top - 21.2)], color=KERATIN, width=2.0,
            smooth=True)
    c.text((xl + 1.0, top - 15.2), r"\text{keratin}", pos="right", color=KERATIN)
    job(top - 18.8, "hold")
    # gap-junction pore
    py = top - 26.0
    c.rounded_rect(g0 - 1.2, py - 1.3, g1 + 1.2, py + 1.3, 0.6, fill=tint(PORE, 0.45), color=PORE, width=1.2)
    small_molecule(c, (mid, py), r=0.6, color=SMALL)
    job(py, "share")
    # base: integrins and a hemidesmosome on the basement membrane
    c.segment((xl - 0.6, base - 0.4), (xr + 0.6, base - 0.4), color=MATRIX, width=2.2)
    for fx in (7.0, 25.0):
        for dx in (-0.8, 0.8):
            c.segment((fx + dx, base), (fx + dx, base - 0.4), color=REACH, width=1.6)
            c.circle((fx + dx, base - 0.4), 0.6, fill=tint(REACH, 0.4), color=REACH)
    c.curve([(5.0, base + 4.0), (7.0, base + 1.0), (9.0, base + 4.0)], color=KERATIN, width=1.8, smooth=True)
    c.text((xl + 1.0, base + 5.0), r"\text{basement membrane}", pos="right", color=MATRIX)
    job(base - 0.4, "anchor")
    not_to_scale(c, (mid, base - 4.0), pos="below")
