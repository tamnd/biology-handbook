"""G2, Chapter 10, fig:g2-10-glucose-effect (section 4). The door of lactose and the two proteins on the DNA, with glucose and without it."""

from _g2_10 import CELL, REP, dna, gene, glucose, head, inch, lactose, reading, repressor, say
from bhb.figlib import BACK, FILL, MARK, figure, tint

W, H = 5.29, 3.55
GEN = tint("wall", 0.72)
TOP = 2.62


def gate(c, x, color):
    """A carrier in the membrane: two halves with a channel between them."""
    for m in (-1, 1):
        c.rounded_rect(min(x + m * 0.06, x + m * 0.20), TOP - 0.17, max(x + m * 0.06, x + m * 0.20), TOP + 0.17, 0.05, fill=tint(color, 0.55), color=color, width=1.0, layer=MARK)


def runner(c, x, y, phosphate):
    """The protein IIA, bare or with its phosphate."""
    c.spline([(x - 0.21, y), (x - 0.17, y + 0.13), (x, y + 0.17), (x + 0.17, y + 0.13), (x + 0.21, y), (x + 0.15, y - 0.13), (x, y - 0.16), (x - 0.15, y - 0.13)], closed=True,
             fill=tint("series3", 0.60), color="series3", width=1.0)
    say(c, x, y, "IIA")
    if phosphate:
        c.circle((x + 0.26, y + 0.14), 0.095, fill=tint("energy", 0.70), color="energy", width=0.8, layer=MARK)
        c.text((x + 0.26, y + 0.14), "P")


def cap(c, x, y):
    pts = [(0, -0.03), (-0.18, -0.02), (-0.25, 0.12), (-0.17, 0.27), (0, 0.21), (0.17, 0.27), (0.25, 0.12), (0.18, -0.02)]
    c.spline([(x + 0.95 * a, y + b) for a, b in pts], closed=True, fill=tint("water", 0.55), color="water", width=1.0)
    for m in (-1, 1):
        c.circle((x + 0.12 * m, y + 0.11), 0.045, fill="signal", color="signal", width=0.4, layer=MARK)


@figure("g2-10-glucose-effect", size=(W, H),
        alt="Two cells side by side. Left, with glucose: glucose enters by its own gate, the protein IIA is bare and plugs the gate of lactose, lactose stays outside, and the "
            "repressor sits on the DNA with a dashed arrow. Right, no glucose: IIA carries a phosphate, the gate is open, lactose enters, the repressor is off, CAP with cyclic AMP "
            "sits beside the promoter, and a full arrow leads into the genes.")
def glucose_effect(c):
    inch(c, W, H)
    for k, x in enumerate((0.02, 2.72)):
        sweet = k == 0
        head(c, x + 1.27, H - 0.11, ("With glucose", "Glucose is gone")[k])
        c.rounded_rect(x, 0.03, x + 2.55, TOP, 0.24, fill=CELL, color="membrane", width=3.2, layer=BACK)
        gx, lx = x + 0.55, x + 1.80
        gate(c, gx, "energy")
        gate(c, lx, "series1")
        y = 0.52
        dna(c, x + 0.24, x + 2.31, y)
        gene(c, x + 0.36, x + 0.72, y, "")
        gene(c, x + 0.80, x + 1.06, y, "P", italic=False)
        gene(c, x + 1.13, x + 1.40, y, "O", fill=tint("series2", 0.72), color=REP)
        gene(c, x + 1.54, x + 2.18, y, "Z", fill=GEN)
        reading(c, x + 1.10, x + 2.24, y - 0.27, on=not sweet)
        if sweet:
            glucose(c, gx - 0.30, 3.00)
            glucose(c, gx, 2.94)
            c.arrow((gx, 2.82), (gx, 2.28), color="energy", width=1.3)
            glucose(c, gx, 2.14)
            say(c, gx, 1.92, "glucose")
            runner(c, lx, TOP - 0.31, False)
            lactose(c, lx - 0.22, 2.96)
            lactose(c, lx + 0.34, 3.04)
            say(c, lx - 0.52, 2.96, "lactose", pos="left", gap=0)
            repressor(c, x + 1.265, y + 0.12, 1.25)
            say(c, x + 1.60, y + 0.42, "repressor", pos="right", gap=0)
        else:
            lactose(c, lx + 0.36, 3.02)
            lactose(c, lx - 0.10, 2.95)
            c.arrow((lx, 2.84), (lx, 2.28), color="series1", width=1.3)
            lactose(c, lx, 2.14)
            say(c, lx - 0.52, 2.96, "lactose", pos="left", gap=0)
            runner(c, x + 1.10, 2.10, True)
            cap(c, x + 0.54, y + 0.13)
            say(c, x + 0.54, y + 0.54, "CAP")
            c.circle((x + 0.20, 1.52), 0.045, fill="signal", color="signal", width=0.4, layer=FILL)
            say(c, x + 0.29, 1.52, "cyclic AMP", pos="right", gap=0)
            c.arrow((x + 0.30, 1.38), (x + 0.42, 1.22), color="muted", width=0.8)
            repressor(c, x + 1.86, 1.02, 1.25, turn=-10, full=True)
