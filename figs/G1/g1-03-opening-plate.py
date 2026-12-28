"""G1, Chapter 3, fig:opening-plate. Mendel's count of 7,324 seeds, 5,474 round and 1,850 wrinkled, each bar set
beside the dashed line a clean three to one split would give: 5,493 and 1,831. Close, but not exact.
"""

from _g1_03 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


SCALE = 4.4 / 5474.0
BASE = 0.0


@figure("g1-03-opening-plate", size=(w(1), 2.9), aspect="auto",
        alt="Two tall bars for Mendel's count of 7,324 pea seeds. The left bar, round seeds, reaches 5,474; the right"
            " bar, wrinkled seeds, reaches 1,850. A faint dashed line is drawn across each bar at the height a clean"
            " three to one split would give: 5,493 for round and 1,831 for wrinkled. The observed bars sit a little"
            " below and a little above the dashed lines, close but not exact. A label on the right reads observed"
            " 5,474 to 1,850, a ratio of 2.96 to 1. Below, a short note: the count is near three to one, but not on"
            " it.")
def opening_plate(c):
    xr, xw = 2.2, 5.2
    bw = 1.5
    # observed bars
    bar(c, xr, BASE, 5474 * SCALE, bw, fill=tint("accent", 0.5), edge="ink")
    bar(c, xw, BASE, 1850 * SCALE, bw, fill=tint("accent", 0.5), edge="ink")
    # expected dashed lines across each bar
    yr, yw = 5493 * SCALE, 1831 * SCALE
    c.segment((xr - bw / 2 - 0.3, yr), (xr + bw / 2 + 0.3, yr), color="ink", width=1.0, dash="dashed")
    c.segment((xw - bw / 2 - 0.3, yw), (xw + bw / 2 + 0.3, yw), color="ink", width=1.0, dash="dashed")
    c.text((xr + bw / 2 + 0.35, yr), "5,493", pos="right", size="footnotesize", color="mutedtext")
    c.text((xw + bw / 2 + 0.35, yw), "1,831", pos="right", size="footnotesize", color="mutedtext")
    # counts on top of each bar
    c.text((xr, 5474 * SCALE + 0.06), "5,474", pos="above", size="footnotesize")
    c.text((xw, 1850 * SCALE), "1,850", pos="above", size="footnotesize")
    # baseline and labels
    c.segment((1.0, BASE), (6.4, BASE), color="ink", width=1.0)
    c.text((xr, BASE - 0.1), "round", pos="below", size="footnotesize")
    c.text((xw, BASE - 0.1), "wrinkled", pos="below", size="footnotesize")
    # side note
    c.text((7.0, 3.3), "observed", pos="right", size="footnotesize")
    c.text((7.0, 2.9), "5,474 to 1,850", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.0, 2.5), "a ratio of 2.96 to 1", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.0, 1.6), "dashed line:", pos="right", size="footnotesize")
    c.text((7.0, 1.2), "an exact 3 to 1 split", pos="right", size="footnotesize", color="mutedtext")
    c.text((3.7, BASE - 0.85), "near three to one, but not on it", pos="center", size="footnotesize",
           color="mutedtext")
