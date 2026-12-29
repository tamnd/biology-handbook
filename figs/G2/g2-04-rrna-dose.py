"""G2, Chapter 4, fig:g2-04-rrna-dose. RNA bound by the DNA of flies with one to four organisers of the nucleolus, read from
Fig. 1 of Ritossa and Spiegelman (1965), with the levels that equal doses predict."""

import numpy as np
from _g2_04 import CODE, RNA, inch, rows, say, tint  # noqa: F401
from bhb.figlib import BACK, figure

W, H, X, Y = 4.0, 2.65, 4.4, 0.58
COL = {1: tint(RNA, 0.42), 2: tint(RNA, 0.2), 3: RNA, 4: "#0A4F49"}


@figure(
    "g2-04-rrna-dose",
    size=(5.3, 3.5),
    alt=(
        "Ribosomal RNA added, 0 to 4.2 micrograms, across; RNA bound, 0 to 0.54 percent of the DNA, upwards. Four groups of "
        "points rise and level off for one, two, three and four doses. Dashed lines at 0.135, 0.270, 0.405 and 0.540 mark the "
        "expected levels. The points for two to four doses end near their lines, those for one dose a little above."
    ))
def rrna_dose(c):
    inch(c)

    def at(x, y):
        return (x * W / X, y * H / Y)

    c.segment((0, 0), (W, 0), width=1.0)
    c.segment((0, 0), (0, H), width=1.0)
    for x in range(5):
        c.segment(at(x, 0), (at(x, 0)[0], -0.05), width=0.8)
        c.text((at(x, 0)[0], -0.17), str(x))
    for y in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
        c.segment(at(0, y), (-0.05, at(0, y)[1]), width=0.8)
        c.text((-0.09, at(0, y)[1]), f"{y:.1f}" if y else "0", pos="left", gap=0)
    say(c, W / 2, -0.42, "ribosomal RNA added (micrograms)")
    say(c, -0.35, H + 0.2, "RNA bound (\\% of the DNA)", pos="right")
    points = {}
    for r in rows("ribosomal-rna-dose", "points.csv"):
        points.setdefault(int(r["dose"]), {}).setdefault(float(r["rna_added_ug"]), []).append(float(r["bound_percent"]))
    for d, by in points.items():
        level = 0.135 * d
        c.segment(at(0, level), at(X, level), color=COL[d], width=1.1, dash="dashed", layer=BACK)
        xs = sorted(by)
        c.path([(0, 0), *[at(x, np.mean(by[x])) for x in xs]], color=COL[d], width=1.0)
        for x in xs:
            for v in by[x]:
                c.circle(at(x, v), 0.05, fill=COL[d], color="white", width=0.7)
        say(c, W + 0.08, at(0, level)[1], {1: "one dose", 2: "two doses", 3: "three doses", 4: "four doses"}[d], pos="right")
