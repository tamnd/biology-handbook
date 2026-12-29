"""G2, Chapter 5, fig:g2-05-strip. From the search to the release in six rows. Not to scale."""

from _g2_05 import CODE, boxes, bubble, dna, hairpin, inch, pol, say, sigma, thread  # noqa: F401
from bhb.figlib import figure

PANELS = 6  # the six rows
HIGH = 0.565
NAMES = ["1 find", "2 open", "3 false starts", "4 leave", "5 grow", "6 stop"]


@figure(
    "g2-05-strip",
    size=(5.29, 3.6),
    alt=(
        "Six rows, one below the other, each with the same blue DNA. Row 1, find: a plum polymerase with dark sigma sits on two pale boxes, the DNA is closed. Row 2, open: the two strands part "
        "at the start. Row 3, false starts: two very short orange pieces fall out. Row 4, leave: the polymerase moves to the right with a longer RNA, and sigma stays behind, loose. Row 5, grow: the polymerase is further to the right with a long RNA. "
        "Row 6, stop: the RNA has a small hairpin at its end and is free, and the polymerase has left the closed DNA."
    ))
def strip(c):
    inch(c)
    x0, x1, s = 1.35, 5.0, 1.95  # the ends of the DNA and the middle of the promoter
    for k, name in enumerate(NAMES):
        y = -HIGH * k
        say(c, 0, y, name, pos="right", gap=0)
        boxes(c, s - 0.22, s + 0.1, y, 0.13)
        if k < 3:
            pol(c, s + 0.05, y, 0.78, wide=1.15)
            sigma(c, s - 0.22, s + 0.1, y, h=0.09, letter=False)
        if k == 0:
            dna(c, x0, x1, y)
        elif k < 3:
            bubble(c, x0, s + 0.02, s + 0.44, x1, y, h=0.05)
        else:
            m = {3: 2.95, 4: 4.1, 5: None}[k]
            if m:
                pol(c, m, y, 0.78)
                bubble(c, x0, m - 0.21, m + 0.21, x1, y, h=0.05)
            else:
                dna(c, x0, x1, y)
        if k == 2:
            for u, v in ((2.62, -0.13), (2.8, -0.2)):
                c.path([(u, y + v), (u + 0.13, y + v)], color="rna", width=1.8)
        if k == 3:
            sigma(c, 2.05, 2.37, y + 0.05, h=0.09, letter=False)
            thread(c, [(m + 0.1, y - 0.04), (m - 0.08, y - 0.12), (m - 0.4, y - 0.2), (m - 0.62, y - 0.17)])
        if k == 4:
            thread(c, [(m + 0.1, y - 0.04), (m - 0.08, y - 0.12), (m - 0.4, y - 0.21), (m - 0.9, y - 0.17), (m - 1.4, y - 0.22), (m - 1.75, y - 0.18)])
        if k == 5:
            f, g = hairpin(c, 3.55, y - 0.31, h=0.1, w=0.035)
            thread(c, [f, f + (-0.12, -0.02), (3.0, y - 0.24), (2.4, y - 0.32), (1.9, y - 0.25)])
            c.path([g, g + (0.2, 0)], color="rna", width=1.8)
            pol(c, 4.5, y - 0.25, 0.5)
