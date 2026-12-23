"""F3, Chapter 2, fig:wedge-dash. How a flat drawing shows the third dimension at one carbon. Two bonds lie in the
plane of the paper, a solid wedge comes toward the reader, and a hashed wedge goes behind. Drawn by hand in units of
one bond.
"""

from _f3_02 import hashes, w, wedge  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-wedge-dash", size=(w(0.75), 2.3),
        alt="One central carbon with four bonds that show a tetrahedron on a flat page. Two plain lines go up to the"
            " left and up to the right, marked in the plane of the paper. A solid filled wedge goes down to the"
            " right, marked comes toward you. A hashed wedge, a row of short lines that widen, goes down to the left,"
            " marked goes behind. A note reads: the two wedges turn a flat drawing into a shape in space.")
def wedge_dash(c):
    centre = (0.0, 0.0)
    up_left = (-0.95, 0.55)
    up_right = (0.95, 0.55)
    down_right = (0.6, -0.95)
    down_left = (-0.6, -0.95)
    c.segment(centre, up_left, color="ink", width=1.3)
    c.segment(centre, up_right, color="ink", width=1.3)
    wedge(c, centre, down_right)
    hashes(c, centre, down_left)
    c.label(centre, r"\mathrm{C}", pos="center")
    c.text((up_left[0] - 0.1, up_left[1] + 0.15), "in the plane", pos="above", size="footnotesize")
    c.text((up_right[0] + 0.1, up_right[1] + 0.15), "in the plane", pos="above", size="footnotesize")
    c.text((down_right[0] + 0.2, down_right[1] - 0.1), "comes toward you", pos="below", size="footnotesize")
    c.text((down_left[0] - 0.2, down_left[1] - 0.1), "goes behind", pos="below", size="footnotesize")
    c.text((0.0, 1.35), "two wedges give a shape in space", pos="above", size="footnotesize", color="mutedtext")
