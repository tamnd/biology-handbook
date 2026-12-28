"""F12, Chapter 5, fig:f12-05-summary (summary.md). What a plant wants: light, air above, water, air below, minerals."""

from _f12_05 import WATER, basil, cut_pot, drop, lead, light, roots, say, soil, sun, w

from bhb.figlib import figure

W, H = w(1), 3.4
Y, HIGH, BASE, TOP = 0.26, 1.10, 1.02, 1.34


@figure("f12-05-summary", size=(W, H), aspect="equal",
        alt="One potted plant cut open in the middle, with five labels. Light falls on the leaves from the left. Air goes into a leaf. Water rises from the roots through the stem and goes out at the leaves. Air lies between the crumbs of the soil. Minerals sit in the soil. Under the pot is a hole.")
def draw(c):
    c.view(0, W, 0, H)
    x, rim = 2.60, Y + HIGH
    level = rim - 0.09
    soil(c, x, Y + 0.06, BASE, BASE + (TOP - BASE) * 0.92, level - Y - 0.06, 11, coat=0.015, r=(0.045, 0.08), gap=0.04)
    roots(c, x, level - 0.02, 0.98, 0.84, 9, n=5, width=2.7)
    cut_pot(c, x, Y, TOP, BASE, HIGH, wall=0.065, fill=None)
    drop(c, x, 0.13, 0.06)
    basil(c, [(x, level - 0.05), (x, level + 0.55), (x - 0.03, level + 1.1), (x - 0.08, level + 1.55)], s=0.52, pairs=4, start=0.32)
    sun(c, 0.36, 3.02, 0.15, 12)
    light(c, 0.72, 2.92, n=3, gap=0.30, length=0.80, tilt=-0.14)
    say(c, 0.36, 2.52, "light", pos="center", gap=0)
    # water: up the stem and out at the leaves
    c.path([(x, level - 0.42), (x, level + 0.42)], color="white", width=4.6, arrow="->")
    c.path([(x, level - 0.42), (x, level + 0.40)], color=WATER, width=2.6, arrow="->")
    c.spline([(x + 0.33, 2.48), (x + 0.62, 2.62), (x + 0.92, 2.66)], color=WATER, width=2.4, arrow="->")
    c.spline([(x + 0.22, 2.82), (x + 0.50, 3.00), (x + 0.80, 3.08)], color=WATER, width=2.4, arrow="->")
    say(c, x + 1.06, 2.84, "water out", pos="right", gap=0)
    # air into a leaf
    c.path([(x + 1.00, 1.85), (x + 0.55, 1.85)], color="ink", width=1.8, arrow="->")
    say(c, x + 1.06, 1.85, "air in", pos="right", gap=0)
    say(c, x - 1.10, 0.92, "air in the soil", pos="left", gap=0)
    lead(c, (x - 1.06, 0.92), (x - 0.50, 0.90))
    say(c, x + 1.06, 0.72, "minerals", pos="right", gap=0)
    lead(c, (x + 1.00, 0.72), (x + 0.42, 0.70))
