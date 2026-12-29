"""E4, Chapter 5, fig:e4-05-shale-clock. Rhenium and osmium in black shale of Baffin Island, arctic Canada, from the table of
gibson2018: Arctic Bay Formation, below the fossils (five pieces), and Victor Bay Formation, above them (six pieces)."""

from _e4_05 import w
from bhb.figlib import figure

W, H = w(1), 3.2
BELOW = [(757.68, 14.80), (490.77, 10.12), (445.38, 9.28), (501.16, 10.27), (432.12, 9.07)]
ABOVE = [(166.36, 4.15), (246.74, 5.61), (236.08, 5.46), (416.96, 8.58), (403.94, 8.39), (355.79, 7.54)]


@figure("e4-05-shale-clock", size=(W, H), aspect="equal",
        alt="A plot of osmium-187 against rhenium-187, both for each atom of osmium-188. Five full dots from below the fossil and six "
            "open dots from above it lie on two close, parallel, rising lines. A flat dashed line is marked age zero.")
def shale_clock(c):
    c.view(0, W, 0, H)
    x0, y0, kx, ky = 0.52, 0.56, 4.10 / 800, 2.45 / 16

    def at(a, b):
        return (x0 + kx * a, y0 + ky * b)

    c.segment(at(0, 0), at(815, 0), color="ink", width=0.8)
    c.segment(at(0, 0), at(0, 16.4), color="ink", width=0.8)
    for t in range(0, 801, 200):
        c.segment(at(t, 0), (at(t, 0)[0], y0 - 0.05), color="ink", width=0.8)
        c.text((at(t, 0)[0], y0 - 0.15), str(t), pos="center")
    for t in range(0, 17, 4):
        c.segment(at(0, t), (x0 - 0.05, at(0, t)[1]), color="ink", width=0.8)
        c.text((x0 - 0.07, at(0, t)[1]), str(t), pos="left")
    c.segment(at(0, 1.448), at(800, 1.448), color="muted", width=1.0, dash="dashed")
    c.segment(at(0, 1.250), at(450, 1.250 + 0.017651 * 450), color="series2", width=1.0)
    c.segment(at(0, 1.448), at(800, 1.448 + 0.017623 * 800), color="series1", width=1.3)
    for p in ABOVE:
        c.circle(at(*p), 0.045, color="series2", width=1.2, fill="white")
    for p in BELOW:
        c.circle(at(*p), 0.045, color="series1", width=1.0, fill="series1")
    c.text(at(545, 14.6), "shale below the fossil:", pos="left", color="series1")
    c.text(at(545, 13.4), "1,048 million years", pos="left", color="series1")
    c.text(at(420, 5.6), "shale above it: 1,046 million years", pos="right", color="series2")
    c.text(at(530, 2.4), "a rock of age zero", pos="right", color="muted")
    c.text((x0 + 0.08, y0 + 2.62), "osmium-187", pos="right")
    c.text((x0 + 2.05, 0.14), "rhenium-187 (both for one atom of osmium-188)", pos="center")
