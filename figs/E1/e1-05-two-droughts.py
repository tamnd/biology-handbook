"""E1, Chapter 5, fig:e1-05-two-droughts. The shift of the survivors in units of the standard deviation in two droughts
(Grant and Grant 1995, as printed in Linnen and Hoekstra 2009): 1976 to 1977 body size +0.74, beak traits +0.53 to
+0.63; 1984 to 1986 body size -0.11, beak traits -0.17 to -0.03."""

from _e1_05 import CODE, slab, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

ROWS = [(2.35, "1976 to 1977", 0.74, 0.53, 0.63), (1.0, "1984 to 1986", -0.11, -0.17, -0.03)]


@figure("e1-05-two-droughts", size=(w(0.9), 2.6), aspect="auto",
        alt="A graph of the shift of the survivors in units of the spread, from minus 0.4 to plus 0.8, with a vertical"
            " line at zero. The upper row, the drought of 1976 to 1977, has a dot for body size at plus 0.74 and a bar"
            " for the beak traits from plus 0.53 to plus 0.63, both to the right of zero. The lower row, the drought of"
            " 1984 to 1986, has a dot for body size at minus 0.11 and a bar for the beak traits from minus 0.17 to"
            " minus 0.03, both to the left of zero. Words above say smaller birds survived better on the left and"
            " larger birds survived better on the right.")
def two_droughts(c):
    ph.Frame(c, (-0.4, 0.8), (0, 3.3)).axes("", "", xticks=(-0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8), yticks=(), grid=False,
                                            over=(0.03, 0), yat=-0.4)
    c.segment((0, 0), (0, 3.3), color="muted", width=1.0)
    c.text((0.2, 0), "shift of the survivors (standard deviations)", pos="below", gap=16, color="mutedtext")
    c.text((-0.03, 3.6), "\\strut smaller birds survived better", pos="left", gap=0)
    c.text((0.03, 3.6), "\\strut larger birds survived better", pos="right", gap=0)
    for y, years, body, lo, hi in ROWS:
        slab(c, lo, hi, y - 0.42, y - 0.12, tint("ink", 0.7))
        c.point((body, y + 0.2), color="accent", r=3.2)
        c.text((-0.42, y), years, pos="left", gap=4)
        c.text((body, y + 0.2), "body size", pos="above", gap=6, color="accent")
        c.text((lo, y - 0.27), "beak", pos="left", gap=5)
