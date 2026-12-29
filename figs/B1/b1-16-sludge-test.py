"""B1, Chapter 16, fig:b1-16-sludge-test (section 3). Ammonia in sewage with active sludge, steamed sludge and no sludge. Table X of Ardern and Lockett (1914), in mg/L."""

import numpy as np

from _b1_16 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 2.85
T = (0, 3, 9, 18)
DATA = {"steam": (29.5, 28.6, 26.4, 25.0), "none": (28.6, 28.6, 23.6, 20.7), "active": (29.5, 27.1, 17.2, 5.7)}


@figure("b1-16-sludge-test", size=(W, H), aspect="equal",
        alt="Ammonia in milligrams per litre against hours with air, at 0, 3, 9 and 18 hours. Steamed sludge, open squares: 29.5, 28.6, 26.4, 25.0. No sludge, open "
            "circles: 28.6, 28.6, 23.6, 20.7. Active sludge, filled points in the accent colour: 29.5, 27.1, 17.2, 5.7.")
def test(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 18), (0, 32), box=(0.42, 0.50, 3.60, H - 0.36))
    f.axes("", "", xticks=(0, 3, 6, 9, 12, 15, 18), yticks=(0, 10, 20, 30), xticklabels=("0", "3", "6", "9", "12", "15", "18"), yticklabels=("0", "10", "20", "30"), grid=False, over=(0.10, 0.06))
    for name, y in DATA.items():
        p = [np.array(f(a, b)) for a, b in zip(T, y)]
        c.path(p, color="accent" if name == "active" else "ink", width=1.8 if name == "active" else 1.0)
        for q in p:
            if name == "active":
                c.circle(q, 0.045, fill="accent", color="accent", width=0.8)
            elif name == "none":
                c.circle(q, 0.045, fill="white", color="ink", width=1.0)
            else:
                d = 0.042
                c.polygon([q + (-d, -d), q + (d, -d), q + (d, d), q + (-d, d)], fill="white", color="ink", width=1.0)
    for y, words, col in ((25.0, "steamed sludge", "ink"), (20.7, "no sludge", "ink"), (5.7, "active sludge", "accent")):
        say(c, f(18, y)[0] + 0.12, f(18, y)[1], words, pos="right", color=col)
    say(c, 0.02, H - 0.12, "ammonia, mg in one litre", pos="right")
    say(c, (0.42 + 3.60) / 2, 0.12, "hours with air")
