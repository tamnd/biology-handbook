"""M2, Chapter 11, fig:m2-11-summary. The chapter on one page: matter in, steps, matter out."""

import numpy as np
from _m2_11 import carbon, coin, dioxide, drop, droplet, hexa, inch, lines, zigzag
from bhb.figlib import figure, tint


@figure(
    "m2-11-summary",
    size=(5.35, 3.1),
    alt=(
        "One line from the left to the right. A droplet of fat; a chain of eight carbon atoms that goes through a plum door into a coloured"
        " room, the matrix; a ring of four arrows with the words four steps, two carbons at a time; two coloured discs on a hexagon,"
        " acetyl-CoA. From there an arrow goes down to carbon dioxide, water and coins of ATP, and an arrow goes up to ketone bodies, made"
        " in the liver. A crossed arrow leads to the word sugar. At the foot: 10 kilograms of fat and 29 of oxygen give 28 of carbon"
        " dioxide and 11 of water."
    ))
def summary(c):
    inch(c)
    c.rounded_rect(1.93, -0.78, 5.28, 1.18, 0.3, fill=tint("accent", 0.93), color="accent", width=1.2, layer=0)
    droplet(c, (0.4, 0.2), 0.34, n=26, fats=6)
    c.text((0.4, -0.32), "fat droplet")
    c.arrow((0.8, 0.2), (1.02, 0.2), width=1.4)
    zigzag(c, (1.16, 0.2), 8, hot=(1, 2), step=0.08, r=0.03, up=0.03)
    c.text((1.4, 0.02), "fatty acid")
    c.rounded_rect(1.84, 0.02, 2.03, 0.38, 0.06, fill=tint("protein", 0.55), color="protein", width=1.0, layer=4)
    lines(c, (1.42, 0.62), "carnitine door")
    c.segment((1.55, 0.54), (1.83, 0.36), color="muted", width=0.7)
    c.arrow((2.08, 0.2), (2.32, 0.2), width=1.4)
    x, y = 2.78, 0.2
    for k in range(4):
        t = np.radians(np.linspace(172 - 90 * k, 108 - 90 * k, 14))
        c.path(np.stack([x + 0.38 * np.cos(t), y + 0.38 * np.sin(t)], axis=1), width=1.5, arrow="->")
        a = np.radians(180 - 90 * k)
        c.circle((x + 0.38 * np.cos(a), y + 0.38 * np.sin(a)), 0.04, n=16, fill="ink", color="ink", width=0.4, layer=4)
    lines(c, (x, y), "four|steps")
    lines(c, (x + 0.05, -0.42), "two carbons|at a time")
    c.arrow((3.24, 0.2), (3.52, 0.2), width=1.4)
    c.segment((3.66, 0.2), (3.98, 0.2), width=1.0, layer=2)
    for k in range(2):
        carbon(c, (3.68 + 0.15 * k, 0.2), "", True, 0.058)
    hexa(c, (4.02, 0.2), r=0.1, word=None)
    c.text((3.82, 0.02), "acetyl-CoA")
    c.arrow((3.82, 0.34), (3.82, 0.72), width=1.3)
    c.text((3.72, 0.88), "ketone bodies (liver)")
    c.path([(4.16, 0.2), (4.52, 0.2)], width=1.3, dash="densely dashed", arrow="->")
    for s in (-1, 1):
        c.segment((4.26, 0.2 - 0.08 * s), (4.4, 0.2 + 0.08 * s), color="accent", width=1.6, layer=5)
    c.text((4.58, 0.2), "sugar", pos="right")
    c.arrow((3.82, -0.1), (3.82, -0.36), width=1.3)
    dioxide(c, (3.5, -0.54), 1.1)
    drop(c, (3.84, -0.54), 1.0)
    coin(c, (4.18, -0.54), r=0.1, word=None)
    c.label((4.32, -0.54), r"\mathrm{ATP}", pos="right")
    w = (("10 kg", "fat"), ("29 kg", "oxygen"), ("28 kg", "carbon dioxide"), ("11 kg", "water"))
    for (m, say), a, s in zip(w, (0.45, 1.5, 3.05, 4.55), ("+", "=", "+", "")):
        c.text((a, -1.1), r"\textbf{" + m.replace(" ", "~") + "}")
        c.text((a, -1.32 - (0.03 if say == "oxygen" else 0)), say)
        if s:
            c.label(({0.45: 0.97, 1.5: 2.22, 3.05: 3.95}[a], -1.2), "\\rightarrow" if s == "=" else "+", pos="center")
