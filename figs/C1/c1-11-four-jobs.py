"""C1, Chapter 11, fig:four-jobs. Four jobs, four joins: hold, seal, share and anchor, one small panel each. A
drawing of our own, not to scale."""


from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_11 import CELL, MEMBRANE, PORE, SMALL, belt, box, button, cell, foot, mat, pore, zip_seal

CODE = "C1"


@figure("c1-11-four-jobs", size=(5.1, 1.95), alt="Four small panels. Hold: two cells pulled apart by arrows, held by a row of rivets between them. Seal: "
            "two cells with the top of the gap closed by a zip, and a drop stopped above it. Share: two cells with a "
            "short tube joining their insides and a small molecule passing through. Anchor: one cell with a foot on a "
            "thin mat. Each panel names its junction.")
def four_jobs(c):
    inches(c, 5.1, 1.95)
    y0, y1 = 0.42, 1.4
    for k, (job, name) in enumerate((("hold", r"adherens junction,\\desmosome"), ("seal", r"tight junction"), ("share", r"gap junction"),
                                     ("anchor", r"hemidesmosome"))):
        x = 0.62 + 1.25 * k
        c.text((x, 1.6), job, pos="above", color="accent", gap=0)
        lines(c, (x, 0.32), name, pos="below", gap=0)
        a, b = x - 0.05, x + 0.05
        if k == 3:
            mat(c, x - 0.45, x + 0.45, y0, y0 + 0.12)
            cell(c, x - 0.28, y0 + 0.2, x + 0.28, y1)
            foot(c, x, y0 + 0.23, y0 + 0.05)
            continue
        box(c, x - 0.4, y0, a, y1, fill=CELL, color=MEMBRANE, width=1.2)
        box(c, b, y0, x + 0.4, y1, fill=CELL, color=MEMBRANE, width=1.2)
        if k == 0:
            belt(c, a, b, 1.12, 1.26, 2, bundle=0.16)
            button(c, a, b, 0.75, long=0.2)
            c.arrow((x - 0.42, 0.98), (x - 0.62, 0.98), color="ink", width=1.4)
            c.arrow((x + 0.42, 0.98), (x + 0.62, 0.98), color="ink", width=1.4)
        elif k == 1:
            zip_seal(c, a, b, 1.05, 1.36)
            c.polygon(shape.place(shape.blob(0.045, 0.045), (x, 1.47)), fill=tint(PORE, 0.3), color=PORE, width=0.8)
        else:
            pore(c, a, b, 0.92, high=0.24, past=0.09, molecule=0)
            c.arrow((x - 0.3, 0.92), (x + 0.32, 0.92), color=SMALL, width=1.0)
            c.circle((x - 0.3, 0.92), 0.04, fill=tint(SMALL, 0.35), color=SMALL, width=0.8)
