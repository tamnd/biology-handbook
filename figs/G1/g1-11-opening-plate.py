"""G1, Chapter 11, fig:opening-plate. A bed of evening primrose as Hugo de Vries grew it: most plants the ordinary
narrow form, one plant plainly new, larger and broad-leaved, arisen in a single step [@devries1901].
"""

from _g1_11 import CODE, primrose, w  # noqa: F401
from bhb.figlib import figure


ORDINARY = [0.9, 2.2, 3.5, 6.1, 7.4, 8.7, 10.0]
NEW_X = 4.8


@figure("g1-11-opening-plate", size=(w(1), 2.9), aspect="equal",
        alt="A bed of evening primrose plants, drawn in a row. Most plants are the same ordinary form, with narrow"
            " leaves and a medium flower, all alike. One plant near the middle is clearly different: it is larger,"
            " with broader leaves and a wider flower, and it is drawn in the accent colour. An arrow points to it with"
            " the label a new form, arisen in one step. A caption strip above the bed reads Hugo de Vries, 1901, who"
            " gave this a name: a mutation.")
def opening_plate(c):
    c.text((5.5, 3.3), "Hugo de Vries, 1901: a new form he called a mutation", pos="center", size="footnotesize")
    c.segment((0.5, 0.35), (11.0, 0.35), color="muted", width=1.0)
    for x in ORDINARY:
        primrose(c, x, 0.4, s=1.0, colour="ink")
    primrose(c, NEW_X, 0.4, s=1.25, colour="accent", big=True)
    c.arrow((NEW_X - 1.2, 2.5), (NEW_X - 0.35, 2.1), color="ink", width=1.0)
    c.text((NEW_X - 1.3, 2.55), "a new form, arisen in one step", pos="left", size="footnotesize", color="accent")
