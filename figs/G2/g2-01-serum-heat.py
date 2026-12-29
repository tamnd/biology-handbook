"""G2, Chapter 1, fig:g2-01-serum-heat (section 2). What the serum of a dog and of a rabbit can do after heating, 1944."""

import numpy as np

from _g2_01 import head, inch, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.46
RH = 0.56


def disc(c, x, y, share):
    r = 0.095
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    if share >= 1:
        c.circle((x, y), r, fill="ink", color="ink", width=0.9)
    elif share > 0:
        t = np.linspace(-np.pi / 2, np.pi / 2, 24) if share == 0.5 else np.linspace(np.pi / 2 - 0.55, np.pi / 2 + 0.55, 24) - np.pi / 2
        q = [(x + r * np.cos(a), y + r * np.sin(a)) for a in t]
        c.path(([(x, y)] if share < 0.5 else []) + q, closed=True, fill="ink", color=None)


@figure("g2-01-serum-heat", size=(W, H), aspect="equal",
        alt="Two panels, dog serum on the left and rabbit serum on the right. Each has three rows of cells for three states of the serum: fresh, heated to 60 degrees, "
            "heated to 65 degrees for the rabbit. The columns ask: does it split DNA, does it destroy the activity, does it split an ester. Dog serum: fresh yes, yes, "
            "yes; heated to 60 degrees no, no, yes. Rabbit serum: fresh yes, yes, yes; 60 degrees yes but slower, yes, almost none; 65 degrees no, no, not told. The first "
            "two columns agree in every row, and the third goes its own way.")
def serum(c):
    inch(c, W, H)
    data = [("Dog serum", [("fresh", (1, "yes"), (1, "yes"), (1, "yes")), (r"60 °C", (0, "no"), (0, "no"), (1, "yes"))]),
            ("Rabbit serum", [("fresh", (1, "yes"), (1, "yes"), (1, "yes")), (r"60 °C", (0.5, "slower"), (1, "yes"), (0.2, "hardly")), (r"65 °C", (0, "no"), (0, "no"), (None, "not told"))])]
    for k, (name, rows) in enumerate(data):
        x0 = 0.0 if k == 0 else 2.76
        cols = [x0 + 0.80, x0 + 1.46, x0 + 2.18]
        head(c, x0 + 1.24, H - 0.12, name)
        top = H - 0.76
        c.rounded_rect(cols[0] - 0.34, top - RH * len(rows) + 0.01, cols[1] + 0.34, H - 0.27, 0.06, fill=tint("accent", 0.88), color="accent", width=0.8)
        for x, (a, b) in zip(cols, (("splits", "DNA"), ("ends the", "activity"), ("splits", "esters")), strict=True):
            say(c, x, H - 0.41, a)
            say(c, x, H - 0.60, b)
        for j, (state, *cells) in enumerate(rows):
            y = top - RH * (j + 0.5)
            c.path([(x0, y + RH / 2), (x0 + 2.52, y + RH / 2)], color="muted", width=0.5)
            say(c, x0, y, state, "right")
            for x, (share, words) in zip(cols, cells, strict=True):
                if share is not None:
                    disc(c, x, y + 0.11, share)
                say(c, x, y + (0.0 if share is None else -0.13), words)
