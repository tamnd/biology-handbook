"""M2, Chapter 3, fig:m2-03-electron-axis. The electrons that each carbon of four molecules can give, on one axis."""

from _m2_03 import FAT, SUGAR, inch, lines
from bhb.figlib import BACK, figure, tint

X0, STEP = 1.15, 0.41
ROWS = [("carbon|dioxide", "ink", {0: 1}, 0), ("glucose", SUGAR, {3: 1, 4: 4, 5: 1}, 24),
        ("palmitic|acid", FAT, {1: 1, 6: 14, 7: 1}, 92), ("methane", "ink", {8: 1}, 8)]


@figure("m2-03-electron-axis", size=(5.29, 2.6),
        alt="Four rows of dots over an axis from 0 to 8, the electrons that a carbon can give. Carbon dioxide: one dot at"
            " 0. Glucose: one at 3, four at 4, one at 5. Palmitic acid: one at 1, fourteen at 6, one at 7. Methane: one at"
            " 8.")
def draw(c):
    inch(c)
    heights, y = (0.42, 0.42, 0.56, 0.42), 0.0
    for (name, col, dots, total), h in zip(ROWS, heights):
        mid = y - h / 2
        lines(c, (X0 - 0.30, mid), name, pos="left", align="right", gap=0)
        for v, n in dots.items():
            rows = {1: [1], 4: [2, 2], 14: [4, 4, 4, 2]}[n]
            for j, m in enumerate(rows):
                for i in range(m):
                    p = (X0 + v * STEP + 0.092 * (i - (m - 1) / 2), mid + 0.10 * ((len(rows) - 1) / 2 - j))
                    c.circle(p, 0.038, n=20, fill=col if col != "ink" else tint("ink", 0.3), color=None)
        c.text((X0 + 8 * STEP + 0.52, mid), str(total), pos="center")
        y -= h
        if name != "methane":
            c.path([(0.0, y), (X0 + 8 * STEP + 0.72, y)], color="light", width=0.6, layer=BACK)
    lines(c, (X0 + 8 * STEP + 0.52, 0.04), "sum", pos="above", gap=0)
    for v in range(9):
        x = X0 + v * STEP
        c.path([(x, y), (x, 0.0)], color="light", width=0.5, layer=BACK)
        c.path([(x, y), (x, y - 0.05)], color="ink", width=0.8)
        c.text((x, y - 0.06), str(v), pos="below", gap=1)
    c.path([(X0 - 0.12, y), (X0 + 8 * STEP + 0.12, y)], color="ink", width=1.0)
    c.text((X0 + 4 * STEP, y - 0.27), "electrons that one carbon can give", pos="below", gap=0)
