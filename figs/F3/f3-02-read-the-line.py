"""F3, Chapter 2, fig:read-the-line. How to read a skeletal line, on pentane. Each corner and each end is a carbon.
The hydrogens are not drawn: a carbon carries enough of them to make four bonds. Drawn by hand in units of one bond.
"""

from _f3_02 import w, zigzag  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-read-the-line", size=(w(0.9), 2.2),
        alt="A skeletal line for pentane: a zigzag of four bonds with five corners, two of them the ends. A note by"
            " the left end reads: an end is a CH3 group, 3 hydrogens hidden. A note by a middle corner reads: a"
            " corner is a CH2 group, 2 hydrogens hidden. Under the line: five carbons and twelve hydrogens, so the"
            " molecular formula is C5H12.")
def read_the_line(c):
    pts = zigzag(5, start=(0.0, 0.0), step=1.5)
    for a, b in zip(pts, pts[1:]):
        c.segment(a, b, color="ink", width=1.4)
    for p in pts:
        c.point(p, color="ink", r=1.6)
    # the left end: a CH3 group
    end = pts[0]
    c.segment((end[0] - 0.1, end[1] + 0.1), (end[0] - 0.9, end[1] + 0.8), color="muted", width=0.7)
    c.text((end[0] - 0.9, end[1] + 0.9), "end: CH3", pos="above", size="footnotesize")
    c.text((end[0] - 0.9, end[1] + 0.55), "3 H hidden", pos="above", size="footnotesize")
    # a middle corner: a CH2 group
    mid = pts[2]
    c.segment((mid[0], mid[1] + 0.1), (mid[0], mid[1] + 0.9), color="muted", width=0.7)
    c.text((mid[0], mid[1] + 1.0), "corner: CH2", pos="above", size="footnotesize")
    c.text((mid[0], mid[1] + 0.65), "2 H hidden", pos="above", size="footnotesize")
    c.label((pts[2][0], -1.1), r"\mathrm{C_5H_{12}}", pos="below")
