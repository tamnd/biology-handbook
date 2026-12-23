"""F3, Chapter 2, fig:count-atoms. How to count the atoms of a skeletal drawing, on 2-methylbutane. Number the
corners and ends to count the carbons; at each one, fill the hydrogens up to four bonds; then add them. Drawn by
hand in units of one bond.
"""

from _f3_02 import w, zigzag  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-count-atoms", size=(w(0.85), 2.4),
        alt="A skeletal drawing of 2-methylbutane: a main zigzag of four carbons with one branch going up from the"
            " second carbon. Each of the five corners and ends is numbered 1 to 5. Beside each is the count of its"
            " hidden hydrogens: 3 at carbon 1, 1 at carbon 2, 2 at carbon 3, 3 at carbon 4, and 3 at the branch"
            " carbon 5. Under the drawing the sum is written: 5 carbons and 3 plus 1 plus 2 plus 3 plus 3 equals 12"
            " hydrogens, so the molecular formula is C5H12.")
def count_atoms(c):
    main = zigzag(4, start=(0.0, 0.0), step=1.5)
    branch = (main[1][0], main[1][1] + 1.5)
    for a, b in zip(main, main[1:]):
        c.segment(a, b, color="ink", width=1.4)
    c.segment(main[1], branch, color="ink", width=1.4)
    labels = [(main[0], "1", "3 H", "below"), (main[1], "2", "1 H", "below"),
              (main[2], "3", "2 H", "below"), (main[3], "4", "3 H", "below"),
              (branch, "5", "3 H", "above")]
    for p, num, hcount, side in labels:
        c.point(p, color="ink", r=1.8)
        dy = 0.35 if side == "above" else -0.35
        c.text((p[0], p[1] + dy), num, pos=side, size="footnotesize", color="mutedtext")
        c.text((p[0] + 0.45, p[1]), hcount, pos="right", size="footnotesize")
    c.label((main[2][0], -1.5), r"\mathrm{C_5H_{12}}", pos="below")
    c.text((main[2][0], -1.05), "5 C, and 3+1+2+3+3 = 12 H", pos="below", size="footnotesize")
