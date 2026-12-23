"""G1, Chapter 10, fig:opening-plate. One ascus of the bread mould Neurospora, pulled out and enlarged, with its
eight spores lying in a single row. The order of dark and pale spores is the record of one meiosis.
"""

from _g1_10 import CODE, ascus, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-10-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="On the left, a flask-shaped fruiting body of the bread mould drawn in outline, with a narrow neck at the"
            " top and several thin tubes packed inside it. An arrow leads from one tube to the right, where it is"
            " drawn much larger as a single ascus: a long capsule holding eight spores in one row, grouped as four"
            " pairs. The top four spores are dark and filled, the bottom four are pale and open. A label by the"
            " enlarged ascus reads eight spores, in the order meiosis made them. A line of small text below reads:"
            " one meiosis, all four products kept and counted.")
def opening_plate(c):
    # the fruiting body (perithecium), a flask in outline with thin asci inside
    c.spline([(1.5, 1.0), (0.7, 1.4), (0.6, 3.2), (1.1, 4.3), (1.35, 4.9), (1.2, 5.3),
              (1.7, 5.3), (1.55, 4.9), (1.8, 4.3), (2.3, 3.2), (2.2, 1.4)],
             color="ink", width=1.1, closed=True, fill=tint("ink", 0.9))
    for dx in (-0.45, -0.15, 0.15, 0.45):
        c.segment((1.45 + dx, 1.5), (1.45 + dx, 4.1), color="muted", width=0.8)
    c.text((1.45, 0.6), "fruiting body", pos="below", size="footnotesize", color="mutedtext")
    # arrow to the enlarged ascus
    c.arrow((2.5, 3.0), (4.0, 3.0), color="ink", width=1.0)
    # the enlarged ascus, vertical, eight spores
    ax = 5.6
    ascus(c, ax, 5.3, "AAAAaaaa", r=0.26, gap=0.58, pair_gap=0.18)
    c.text((ax + 0.75, 3.1), "eight spores,", pos="right", size="footnotesize")
    c.text((ax + 0.75, 2.7), "in the order", pos="right", size="footnotesize")
    c.text((ax + 0.75, 2.3), "meiosis made them", pos="right", size="footnotesize")
    c.text((5.3, 0.3), "one meiosis, all four products kept and counted",
           pos="center", size="footnotesize", color="mutedtext")
