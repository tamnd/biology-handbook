"""G2, Chapter 11, fig:g2-11-tissue-messages (section 2). Medians of GTEx v8 for eight genes in seven tissues (data/G2/tissue-messages)."""

import math

from _g2_11 import inch, rows, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.35
SETS = ("tissue-messages",)
GENES = ("HBB", "ALB", "PRSS1", "PGC", "CKM", "KRT1", "TG", "ACTB")
TISSUES = ("blood", "liver", "pancreas", "stomach", "muscle", "skin", "thyroid")
X0, DX, Y0, DY = 0.86, 0.565, 2.78, 0.355


def radius(tpm):
    """The area of the circle grows with the logarithm of 1 plus the count."""
    return 0.168 * math.sqrt(math.log10(1 + tpm) / math.log10(1 + 267405))


@figure("g2-11-tissue-messages", size=(W, H),
        alt="A table of circles with eight genes as rows and seven tissues as columns. HBB has its largest circle in blood, ALB in liver, PRSS1 in pancreas, PGC in stomach, CKM in muscle, KRT1 in skin and "
            "TG in thyroid. These circles lie on a diagonal and are orange. The other circles of these rows are smaller and pale. The last row, ACTB, has a large blue circle in each tissue.")
def table(c):
    inch(c, W, H)
    data = {r["gene"]: {t: float(r[t]) for t in TISSUES} for r in rows("tissue-messages", "medians.csv")}
    for j, t in enumerate(TISSUES):
        say(c, X0 + DX * j, 3.20 if j % 2 == 0 else 3.04, t)
    for i, g in enumerate(GENES):
        y = Y0 - DY * i
        c.segment((X0 - 0.26, y), (X0 + 6 * DX + 0.26, y), color=tint("muted", 0.75), width=0.5, layer=BACK)
        say(c, X0 - 0.32, y, r"\textit{" + g + "}", pos="left")
        top = max(TISSUES, key=lambda t, g=g: data[g][t])
        if g != "ACTB":
            assert GENES.index(g) == TISSUES.index(top), (g, top)
        for j, t in enumerate(TISSUES):
            fam = "series1" if g == "ACTB" else "series2" if t == top else "muted"
            c.circle((X0 + DX * j, y), radius(data[g][t]), fill=tint(fam, 0.25 if fam != "muted" else 0.70), color=fam, width=0.6)
    x = W - 0.36
    say(c, x, Y0, "count")
    for k, (n, words) in enumerate(((100000, "100,000"), (1000, "1,000"), (10, "10"))):
        y = (2.42, 1.84, 1.38)[k]
        c.circle((x, y), radius(n), fill=tint("muted", 0.70), color="muted", width=0.6)
        say(c, x, y - radius(n) - 0.10, words)
