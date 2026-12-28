"""C1, Chapter 11, fig:summary-four-joins. The whole chapter on one pair of cells: every join in its place, top to
bottom, each marked with its one job. A drawing of our own, not to scale."""


from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import ACTIN, KERATIN, MATRIX, belt, button, cell, foot, lead, mat, pore, zip_seal

CODE = "C1"


@figure("c1-11-summary-four-joins", size=(5.1, 3.2), alt="Two cells of a sheet, drawn large, with all the joins of the chapter in place from top to bottom:"
            " the tight junction seal, the adherens belt, the desmosome buttons with keratin, a gap junction pore,"
            " and at the base the integrins and hemidesmosome on the basement membrane. Each is labelled with its"
            " name and its one job: seal, hold, hold, share, anchor.")
def summary_four_joins(c):
    inches(c, 5.1, 3.2)
    a, b, y0, y1 = 1.5, 1.66, 0.42, 3.0
    mat(c, 0.1, 3.06, y0 - 0.24, y0 - 0.08)
    for p, q in ((0.2, a), (b, 2.96)):
        cell(c, p, y0, q, y1)
        c.polygon(shape.place(shape.blob(0.16, 0.22), ((p + q) / 2 + (0.3 if p > 1 else -0.3), 1.35)), fill=tint("dna", 0.7), color="dna", width=0.8)
        foot(c, (p + q) / 2 + (0.12 if p > 1 else -0.12), y0 + 0.03, y0 - 0.17)
    zip_seal(c, a, b, 2.62, 2.95)
    belt(c, a, b, 2.22, 2.42, 3)
    button(c, a, b, 1.85)
    button(c, a, b, 1.52)
    pore(c, a, b, 1.05, high=0.26)
    lead(c, (0.75, 2.55), (1.14, 2.43))
    c.text((0.73, 2.55), "actin", pos="left", color=ACTIN, gap=0)
    lead(c, (0.75, 1.9), (1.2, 1.92))
    c.text((0.73, 1.9), "keratin", pos="left", color=KERATIN, gap=0)
    for v, name, job, q in ((2.78, "tight junction", "seal", (b, 2.78)), (2.32, "adherens belt", "hold", (b + 0.36, 2.32)), (1.69, "desmosomes", "hold", None),
                            (1.05, "gap junction", "share", (b + 0.09, 1.05)), (0.34, "hemidesmosome", "anchor", (2.55, 0.34))):
        if q:
            lead(c, (3.16, v), q)
        else:
            lead(c, (3.16, v), (b + 0.34, 1.82))
            lead(c, (3.16, v), (b + 0.34, 1.55))
        c.text((3.18, v), name, pos="right", gap=0)
        c.text((4.98, v), job, pos="left", color="accent", gap=0)
    c.text((3.0, 0.1), "basement membrane", pos="right", color=MATRIX, gap=0)
    lead(c, (2.98, 0.1), (2.9, 0.22))
