"""F11, Chapter 10, fig:opening-plate. A plant, a track and the sheet of the application WO 98/46243 [@wo9846243]. The
entries are those of the application; the dashed line at the end is ours. The drawing shows no real place.
"""

from _f11_10 import CODE, GROUND, PAPER, box, hoodia, oval, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f11-10-opening-plate", size=(w(1), 2.95), aspect="equal",
        alt="Two halves. On the left, open dry ground with a low plant of thick upright stems and a flat flower, and a "
            "line of human footprints that passes it. On the right, a sheet with the heading International patent "
            "application, WO 98/46243. Its lines read: published 22 October 1998; applicant, CSIR, South Africa; "
            "inventors, six names; the plant comes from, and here stands an empty dashed line. A note reads: the San "
            "are not named.")
def opening_plate(c):
    c.path([(0, 0.32), (2.5, 0.32), (2.5, 1.62), (1.9, 1.68), (1.2, 1.63), (0.5, 1.69), (0, 1.65)], closed=True,
           color=None, fill=GROUND)
    c.spline([(0, 1.65), (0.5, 1.69), (1.2, 1.63), (1.9, 1.68), (2.5, 1.62)], color="muted", width=0.9)
    c.circle((2.12, 2.5), 0.17, color="muted", width=0.8, fill="white")
    for x, y in ((0.28, 1.42), (1.2, 1.48), (2.28, 1.4), (1.5, 1.2), (2.3, 0.95), (0.2, 1.05)):
        for d in (-0.05, 0.0, 0.05):
            c.segment((x, y), (x + d, y + 0.09), color="muted", width=0.7)
    for k in range(6):                                         # the track, from the lower left to the right edge
        x, y, s = 0.18 + 0.36 * k, 0.5 + 0.045 * k, 1.0 - 0.06 * k
        up = 0.055 if k % 2 else -0.035
        c.path(oval(x, y + up, 0.075 * s, 0.032 * s, 8), closed=True, color="ink", width=0.6, fill=tint("ink", 0.55))
        c.path(oval(x + 0.115 * s, y + up + 0.016, 0.024 * s, 0.026 * s, 8), closed=True, color="ink", width=0.6,
               fill=tint("ink", 0.55))
    hoodia(c, 0.86, 1.02, 1.35)
    x0 = 2.8
    box(c, x0, 0.32, 5.29, 2.95, fill=PAPER, width=1.2)
    c.text(((x0 + 5.29) / 2, 2.72), "International patent", pos="center", size="small")
    c.text(((x0 + 5.29) / 2, 2.51), "application", pos="center", size="small")
    c.text(((x0 + 5.29) / 2, 2.27), "WO 98/46243", pos="center", size="small")
    c.segment((x0 + 0.2, 2.11), (5.09, 2.11), color="muted", width=0.7)
    for y, a, b in ((1.93, "published", "22 October 1998"), (1.62, "applicant", "CSIR, South Africa"),
                    (1.31, "inventors", "six names")):
        words(c, x0 + 0.12, y, a, color="mutedtext")
        words(c, x0 + 0.98, y, b)
    c.segment((x0 + 0.2, 1.12), (5.09, 1.12), color="muted", width=0.7)
    words(c, x0 + 0.12, 0.94, "the plant comes from")
    c.segment((x0 + 0.2, 0.52), (5.09, 0.52), color="ink", width=1.4, dash="dashed")
    c.text(((x0 + 5.29) / 2, 0.12), "the San are not named", pos="center", size="footnotesize", color="mutedtext")
