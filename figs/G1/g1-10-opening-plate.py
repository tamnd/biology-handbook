"""G1, Chapter 10, fig:opening-plate. One ascus of the bread mould Neurospora, pulled out and enlarged, with its
eight spores lying in a single row. The order of dark and pale spores is the record of one meiosis.
"""

from _g1_10 import CODE, ascus, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-10-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="On the left, a narrow flask-shaped sac, a perithecium of the mould Neurospora, with a neck at the"
            " top. A line leads from it to an enlarged view on the right: a long thin sac, an ascus, standing"
            " upright. Inside the ascus, eight spores lie stacked in a single file. The top four are dark and"
            " filled; the bottom four are open and unfilled. A brace on the right joins the eight spores, with"
            " the words eight spores, in the order meiosis made them. A line below reads one meiosis, all four"
            " products kept and counted.")
def opening_plate(c):
    # the fruiting body (perithecium), a flask in outline with thin asci inside
    c.spline([(1.5, 1.0), (0.7, 1.4), (0.6, 3.2), (1.1, 4.3), (1.35, 4.9), (1.2, 5.3),
              (1.7, 5.3), (1.55, 4.9), (1.8, 4.3), (2.3, 3.2), (2.2, 1.4)],
             color="ink", width=1.1, closed=True, fill=tint("ink", 0.9))
    for dx, top in ((-0.45, 3.4), (-0.15, 4.1), (0.15, 4.1), (0.45, 3.4)):
        c.segment((1.45 + dx, 1.5), (1.45 + dx, top), color="muted", width=0.8)
    c.text((1.45, 0.75), "fruiting body", pos="below", size="footnotesize", color="mutedtext")
    # arrow to the enlarged ascus
    c.arrow((2.5, 3.0), (4.0, 3.0), color="ink", width=1.0)
    # the enlarged ascus, vertical, eight spores
    ax = 5.6
    ascus(c, ax, 5.3, "AAAAaaaa", r=0.26, gap=0.58, pair_gap=0.18)
    c.brace((ax + 0.6, 5.65), (ax + 0.6, 0.25), "")
    c.text((ax + 1.0, 3.35), "eight spores,", pos="right", size="footnotesize")
    c.text((ax + 1.0, 2.95), "in the order", pos="right", size="footnotesize")
    c.text((ax + 1.0, 2.55), "meiosis made them", pos="right", size="footnotesize")
    c.text((5.0, -0.3), "one meiosis, all four products kept and counted",
           pos="center", size="footnotesize", color="mutedtext")
