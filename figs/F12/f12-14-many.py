"""F12, Chapter 14, fig:f12-14-many (06-vaccines-the-many-around-the-few.md). One person with measles and fifteen contacts, for three shares of protected people."""

import numpy as np
from _f12_14 import GREY, PALE, RED, pawn, say, w
from bhb.figlib import figure

W, H = 1.70, 2.12
CASES = {0: 15, 80: 3, 95: 0.75}
assert all(abs(15 * (100 - k) / 100 - v) < 1e-9 for k, v in CASES.items())


@figure("f12-14-many", size=(w(1), 2.40), aspect="equal", panels=3, cols=3,
        alt="Three panels. In each, one ill person in red stands in the middle of a ring of fifteen people. Panel a, nobody protected: all fifteen are red, 15 new cases. "
            "Panel b, 80 of 100 protected: twelve are grey with a ring round them and three are red, 3 new cases. "
            "Panel c, 95 of 100 protected: fourteen are grey with a ring, and one is pale red, for a mean of 0.75 new cases.")
def draw(*cs):
    for c, (share, cases), words in zip(cs, CASES.items(), ("nobody protected", "80 of 100", "95 of 100"), strict=True):
        c.view(0, W, 0, H)
        c.caption = words
        x0, y0, r = W / 2, 1.24, 0.70
        open_ones = {0: range(15), 80: (2, 7, 12), 95: (2,)}[share]
        for i in range(15):
            a = np.radians(90 - 24 * i)
            x, y = x0 + r * np.cos(a), y0 + r * np.sin(a)
            if i in open_ones:
                d = np.array([np.cos(a), np.sin(a)])
                c.arrow(tuple(np.array([x0, y0]) + 0.21 * d), tuple(np.array([x0, y0]) + 0.50 * d), color="accent", width=0.9)
                pawn(c, x, y - 0.11, 0.22, fill=RED if share == 95 else "accent")
            else:
                pawn(c, x, y - 0.0816, 0.17, fill=PALE, color=GREY, ring=True)
        pawn(c, x0, y0 - 0.16, 0.32, fill="accent")
        say(c, x0, 0.32, {15: "15 new cases", 3: "3 new cases", 0.75: "0.75 new cases"}[cases])
        say(c, x0, 0.12, {15: "", 3: "", 0.75: "on average"}[cases]) if share == 95 else None
