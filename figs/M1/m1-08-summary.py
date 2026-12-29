"""M1, Chapter 8, fig:m1-08-summary (summary.md). The pocket, the number and the clock."""

import math

from _m1_08 import Plot, head, inch, ligand, one_pocket, protein, say
from bhb.figlib import figure, tint

W, H = 5.29, 2.45


@figure("m1-08-summary", size=(W, H),
        alt="Three panels. The pocket: a protein with a notch, a ligand, and arrows in and out. The number: a binding curve with a dashed line at one half that meets "
            "the axis at the dissociation constant. The clock: three bars for how long half of the ligand stays, oxygen in myoglobin 0.05 seconds, RNA in Puf4 50 "
            "seconds, biotin in avidin 90 days.")
def summary(c):
    inch(c, W, H)
    head(c, 0.78, H - 0.12, "The pocket")
    head(c, 2.70, H - 0.12, "The number")
    head(c, 4.52, H - 0.12, "The clock")
    qx, qy = protein(c, 0.78, 0.88, 0.46, full=True, width=1.3)
    for m in (-1, 1):
        ligand(c, qx + m * 0.52, qy + 0.50, 0.10)
    c.arrow((qx - 0.40, qy + 0.42), (qx - 0.16, qy + 0.22), width=1.6)
    c.arrow((qx + 0.16, qy + 0.22), (qx + 0.40, qy + 0.42), width=1.6)
    say(c, qx - 0.52, qy + 0.72, "arrives")
    say(c, qx + 0.52, qy + 0.72, "leaves")
    say(c, 0.78, 0.18, "held, and not changed")
    f = Plot(c, (2.04, 0.62, 3.40, 1.86), (0, 8), (0, 1))
    c.path([f(0, 1), f(8, 1)], color="light", width=0.8)
    f.axes([1], [0, 0.5, 1], "free ligand", "", xnames=[r"K_\mathrm{d}"], drop=0.44)
    f.guide((0, 0.5), (1, 0.5), (1, 0))
    f.curve(lambda x: one_pocket(x, 1), 0, 8)
    f.dot(1, 0.5, color="accent", r=2.8)
    say(c, *f(1.5, 0.45), "half full", pos="right", gap=0)
    x0, x1 = 3.86, 5.16

    def x(t):
        return x0 + (x1 - x0) * (math.log10(t) + 2) / 9.2

    for k, (name, t, words) in enumerate((("oxygen, myoglobin", 0.048, "0.05 s"), ("RNA, Puf4", 49.5, "50 s"), ("biotin, avidin", 90 * 86400, "90 days"))):
        y = 1.62 - 0.52 * k
        c.path([(x0, y - 0.08), (x(t), y - 0.08), (x(t), y + 0.08), (x0, y + 0.08)], closed=True, fill=tint("protein", 0.35), color="protein", width=0.8)
        say(c, x0, y + 0.20, name, pos="right", gap=0)
        if k < 2:
            say(c, x(t) + 0.07, y, words, pos="right", gap=0)
        else:
            c.text(((x0 + x(t)) / 2, y), r"\strut " + words, color="white")
    c.segment((x0, 0.40), (x0, 1.76), width=0.9)
    say(c, 4.52, 0.18, "until half has left")
