"""M2, Chapter 8, fig:m2-08-transients. Two tests: the light goes off, or the carbon dioxide goes away. The values are
read from the printed graphs of Calvin and Massini (1952), Fig. 11, and Bassham and co-workers (1954), Fig. 6."""

from _m2_08 import Plot, inch, lines
from bhb.figlib import figure

PGA_DARK = [(-28, 2.7), (-25, 4.4), (-20, 4.6), (-10, 5.5), (0, 5.8), (0.5, 10.8), (2, 10.4), (5, 5.6)]
DI_DARK = [(-28, 1.7), (-25, 3.4), (-20, 4.2), (-10, 5.6), (0, 5.1), (0.5, 0.7), (2, 1.9), (5, 1.5)]
PGA_CO2 = [(0, 16), (10, 17), (30, 15.5), (40, 12.5), (55, 12.6), (70, 11.4), (85, 8), (100, 6), (120, 6.8), (165, 5.8),
           (195, 6.5), (230, 5.8), (280, 7.2), (340, 7.5)]
RU_CO2 = [(0, 9.5), (10, 11.5), (35, 15.7), (50, 21.5), (65, 21), (80, 18), (95, 15.5), (115, 16), (155, 13.8), (190, 16),
          (225, 14.8), (335, 14.8)]


@figure(
    "m2-08-transients",
    size=(5.35, 2.75),
    panels=2,
    alt=(
        "Two graphs with the amount of radioactive carbon upward. In the first, over the last ten minutes of light both curves"
        " are near 5. When the light goes off, 3-phosphoglycerate jumps from 5.8 to about 10.8 and falls to 5.6 after five"
        " minutes, while the sugars with two phosphates drop from 5.1 to 0.7 and stay under 2. In the second, the carbon dioxide"
        " is taken away at time 0. 3-phosphoglycerate falls from 16 to about 6 within 100 seconds, while ribulose"
        " bisphosphate rises from 9.5 to about 21 at 50 seconds and then settles near 15."
    ))
def transients(c1, c2):
    inch(c1), inch(c2)
    c1.caption = "the light goes off"
    f = Plot(c1, 0, 0, 2.0, 1.6, (-10, 6), (0, 13.5))
    p, q = f.at(0, 0), f.at(6, 13.5)
    c1.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="#E3E5EA", color=None, layer=0)
    f.ticks((-10, -5, 0, 5), (0, 5, 10))
    f.series([r for r in DI_DARK if r[0] >= -10], full=False)
    f.series([r for r in PGA_DARK if r[0] >= -10], color="accent")
    c1.text((1.0, -0.38), "minutes")
    c1.text((0.5, 1.48), "light")
    c1.text((1.72, 1.48), "dark")
    lines(c1, (0.52, 1.0), "3-phospho-|glycerate", color="accent")
    lines(c1, (0.6, 0.29), "sugars with|two phosphates")
    c2.caption = "the carbon dioxide goes away"
    g = Plot(c2, 0, 0, 2.05, 1.6, (0, 350), (0, 25))
    g.ticks((0, 100, 200, 300), (0, 10, 20))
    g.series(RU_CO2, full=False)
    g.series(PGA_CO2, color="accent")
    c2.text((1.0, -0.38), "seconds")
    lines(c2, (1.32, 1.25), "ribulose|bisphosphate")
    lines(c2, (1.4, 0.165), "3-phosphoglycerate", color="accent")
