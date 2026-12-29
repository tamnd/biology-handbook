"""A2, Chapter 9, fig:a2-09-landsteiner-table (section 6). Table I of Landsteiner 1901: six sera in rows and the red cells of the same six men in columns."""

import math

import numpy as np

from _a2_09 import head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
NAMES = ["Stoerk", "Pletschnig", "Sturli", "Erdheim", "Zaritsch", "Landsteiner"]
ROWS = ["-++++-", "--++--", "-+--+-", "-+--+-", "--++--", "-++++-"]
X0, DX, Y0, DY = 1.40, 0.655, 2.62, 0.40


def lumps(c, x, y, r, seed):
    rs = np.random.default_rng(seed)
    c.circle((x, y), r, fill="white", color="muted", width=0.7)
    pts = []
    while len(pts) < 8:
        a, d = 2 * math.pi * rs.random(), 0.68 * r * math.sqrt(rs.random())
        p = np.array([x + d * math.cos(a), y + d * math.sin(a)])
        if all(np.hypot(*(p - q)) > 0.36 * r for q in pts):
            pts.append(p)
            c.circle(tuple(p), 0.23 * r, fill="energy", color="energy", width=0.4)


@figure("a2-09-landsteiner-table", size=(W, H), aspect="equal",
        alt="A table with six rows for the serum and six columns for the red cells of the same six men, in the order Stoerk, Pletschnig, Sturli, Erdheim, Zaritsch, "
            "Landsteiner. A disc with lumps means that the cells stick together, an even pale disc that they do not. Row Stoerk: lumps with Pletschnig, Sturli, Erdheim, "
            "Zaritsch. Row Pletschnig: lumps with Sturli and Erdheim. Row Sturli: lumps with Pletschnig and Zaritsch. Row Erdheim: lumps with Pletschnig and Zaritsch. Row "
            "Zaritsch: lumps with Sturli and Erdheim. Row Landsteiner: lumps with Pletschnig, Sturli, Erdheim, Zaritsch.")
def table(c):
    c.view(0, W, 0, H)
    head(c, X0 + 2.5 * DX, 3.42, "red cells of")
    head(c, 0.03, 2.98, "serum of", pos="right")
    for j, name in enumerate(NAMES):
        say(c, X0 + j * DX, 3.16 if j % 2 == 0 else 2.98, name)
    c.segment((0.03, 2.86), (W - 0.03, 2.86), color="ink", width=1.0)
    for i, row in enumerate(ROWS):
        y = Y0 - i * DY
        say(c, 0.03, y, NAMES[i], pos="right")
        c.segment((0.03, y - DY / 2), (W - 0.03, y - DY / 2), color="light", width=0.6)
        for j, m in enumerate(row):
            if m == "+":
                lumps(c, X0 + j * DX, y, 0.15, 10 * i + j)
            else:
                c.circle((X0 + j * DX, y), 0.15, fill=tint("energy", 0.72), color="muted", width=0.7)
    lumps(c, 1.05, 0.16, 0.13, 77)
    say(c, 1.24, 0.16, "lumps", pos="right")
    c.circle((2.75, 0.16), 0.13, fill=tint("energy", 0.72), color="muted", width=0.7)
    say(c, 2.94, 0.16, "even, no lumps", pos="right")
