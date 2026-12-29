"""L1, Chapter 8, fig:l1-08-shore-levels. Where the two barnacles stand at Farland Point, after Connell 1961; the heights
of the tide marks are read from the data set connell-barnacles"""

from _l1_08 import CODE, STRONG, WEAK, rows, slab, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 3.5
MARKS = [("high water, spring tides", 1.5, 4), ("high water, neap tides", 0.9, 21), ("low water, neap tides", -0.9, 77), ("low water, spring tides", -1.6, 96)]
AXIS = 2.05
BARS = [(2.74, 0.9, 1.5, WEAK, "grown", "Chthamalus"), (3.60, 0.0, 1.5, tint("ink", 0.80), "young", "Chthamalus"), (4.46, -1.6, 1.2, STRONG, "grown", "Semibalanus")]


@figure("l1-08-shore-levels", size=(W, H), aspect="auto",
        alt="Four tide marks on a scale of height from -1.6 to 1.5 metres, with the share of the time under water: 4, 21, 77 and 96 percent. Three bars: grown Chthamalus from 0.9 to 1.5 m,"
            " young Chthamalus from 0 to 1.5 m, grown Semibalanus from -1.6 to about 1.2 m.")
def shore_levels(c):
    c.view(0, W, -1.85, 2.30)
    for name, y, share in MARKS:
        c.segment((AXIS, y), (W - 0.02, y), color="muted", width=0.7, dash="dashed")
        c.text((0.0, y + 0.10), "\\strut " + name, pos="right", gap=0)
        c.text((0.0, y - 0.12), f"\\strut {share}~\\%", pos="right", gap=0, color="mutedtext")
        c.text((AXIS, y), f"${y}$", pos="left", gap=5)
    c.text((AXIS, 0), "$0$", pos="left", gap=5)
    c.text((0.0, 0.0), "\\strut mid-tide level", pos="right", gap=0)
    c.segment((AXIS, 0), (W - 0.02, 0), color="muted", width=0.7)
    c.segment((AXIS, -1.80), (AXIS, 1.72), color="ink", width=1.0, arrow="->")
    for y in (0, 1.5, 0.9, -0.9, -1.6):
        c.segment((AXIS - 0.05, y), (AXIS, y), color="ink", width=1.0)
    c.text((0.0, 2.13), "\\strut tide mark and", pos="right", gap=0, color="mutedtext")
    c.text((0.0, 1.92), "\\strut time under water", pos="right", gap=0, color="mutedtext")
    c.text((AXIS - 0.02, 2.13), "\\strut height (m)", color="mutedtext")
    for x, lo, hi, fill, age, name in BARS:
        slab(c, x - 0.17, x + 0.17, lo, hi, fill, width=1.0)
        c.text((x, 2.13), "\\strut " + age)
        c.text((x, 1.92), f"\\strut\\textit{{{name}}}")
