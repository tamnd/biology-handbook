"""P1, Chapter 12, fig:p1-12-summary (summary.md). One round, three shares, spore or seed."""

import numpy as np

from _p1_12 import DIP, HAP, bean_seed, head, say, sets, spore, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55


@figure("p1-12-summary", size=(W, H - 0.22), aspect="equal",
        alt="Three panels. One round: a ring with a teal half marked n and a purple half marked 2n, with fertilisation at one meeting point and meiosis at the "
            "other. Three shares: for moss, fern and bean a bar in two parts, with a large haploid part for the moss, two parts for the fern, and a narrow haploid "
            "part for the bean. Spore or seed: one round cell marked n beside a bean seed that holds an embryo marked 2n.")
def summary(c):
    c.view(0, W, 0.22, H)
    # one round
    x, y, r = 0.90, 1.20, 0.60
    head(c, x, H - 0.13, "One round")
    for a, fill in ((180, HAP), (-180, DIP)):
        t = np.radians(np.linspace(90, 90 + a, 70))
        c.polygon(sh.tube(np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1), 0.17), fill=fill, color="ink", width=0.8)
    for m in (-1, 1):
        c.polygon([(x + m * r - 0.055, y + m * 0.045), (x + m * r + 0.055, y + m * 0.045), (x + m * r, y - m * 0.065)], fill="ink", color="white", width=0.7)
    c.circle((x, y + r), 0.085, fill="white", color="ink", width=1.4)
    c.polygon([(x - 0.075, y - r - 0.075), (x + 0.075, y - r - 0.075), (x + 0.075, y - r + 0.075), (x - 0.075, y - r + 0.075)], fill="white", color="ink", width=1.4)
    sets(c, x - 0.30, y)
    sets(c, x + 0.30, y, two=True)
    say(c, x, y + r + 0.23, "fertilisation")
    say(c, x, y - r - 0.24, "meiosis")
    # three shares
    x0, long = 2.42, 1.06
    head(c, 2.62, H - 0.13, "Three shares")
    for k, (name, part) in enumerate((("moss", 0.82), ("fern", 0.30), ("bean", 0.03))):
        v = 1.72 - 0.42 * k
        say(c, x0 - 0.08, v, name, pos="left")
        c.polygon([(x0, v - 0.12), (x0 + part * long, v - 0.12), (x0 + part * long, v + 0.12), (x0, v + 0.12)], fill=HAP, color="ink", width=0.8)
        c.polygon([(x0 + part * long, v - 0.12), (x0 + long, v - 0.12), (x0 + long, v + 0.12), (x0 + part * long, v + 0.12)], fill=DIP, color="ink", width=0.8)
    sets(c, x0 + 0.12, 0.56)
    sets(c, x0 + long - 0.14, 0.56, two=True)
    # spore or seed
    x = 4.42
    head(c, x + 0.05, H - 0.13, "Spore or seed")
    spore(c, x - 0.40, 1.68, 0.11, width=1.1)
    sets(c, x - 0.10, 1.68)
    bean_seed(c, x, 1.02, 1.16, cut=True)
    sets(c, x + 0.72, 1.02, two=True)
