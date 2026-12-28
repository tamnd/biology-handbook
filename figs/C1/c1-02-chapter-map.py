"""C1, Chapter 2, fig:chapter-map. The path of the chapter: from the elephant and the mouse to the limits of the
rule, with the lab hanging below. No scale."""

import numpy as np

from _c1_kit import Part, inches, lines
from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, KEY, crooked  # noqa: F401

HW, HH = 0.4, 0.42       # half width and half height of a box, in inches


def box(c, at, num, words, icon):
    """A rounded box of the path: the number of the section and a small icon in the upper row, the title below."""
    x, y = at
    c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.07, color="ink", width=1.0, fill=tint(LIVING, 0.88))
    c.circle((x - 0.24, y + 0.26), 0.1, color="ink", width=0.8, fill="white")
    c.label((x - 0.24, y + 0.26), str(num), pos="center", size="footnotesize")
    icon(Part(c, (x + 0.12, y + 0.26), 0.42), (0, 0))
    lines(c, (x, y - 0.13), words, size="footnotesize")


def link(c, a, b):
    """An arrow from the edge of box a to the edge of box b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    if abs(a[0] - b[0]) < 0.1:
        p, q = a - (0, HH + 0.02), b + (0, HH + 0.03)
    else:
        lean = np.sign(b[1] - a[1]) * 0.16
        p, q = a + (HW + 0.02, lean), b + (-HW - 0.03, -lean)
    c.path([p, q], color="muted", width=1.0, arrow="->")


def ic_sizes(c, p):
    c.circle((p[0] - 0.2, p[1]), 0.24, color="ink", width=0.6, fill=tint(LIVING, 0.6))
    c.circle((p[0] + 0.3, p[1]), 0.12, color="ink", width=0.6, fill=tint(LIVING, 0.6))


def ic_cube(c, p):
    x, y, s, d = p[0] - 0.28, p[1] - 0.26, 0.38, 0.15
    for face in ([(0, 0), (s, 0), (s, s), (0, s)], [(0, s), (s, s), (s + d, s + d), (d, s + d)],
                 [(s, 0), (s + d, d), (s + d, s + d), (s, s)]):
        c.polygon([(x + a, y + b) for a, b in face], color="ink", width=0.6, fill="white")


def ic_diffuse(c, p):
    crooked(c, (p[0] - 0.45, p[1]), (p[0] + 0.45, p[1]), color=KEY, width=0.8, steps=7, wobble=0.14, seed=1)


def ic_feed(c, p):
    c.circle(p, 0.26, color="ink", width=0.6, fill=tint(LIVING, 0.6))
    c.point(p, color=KEY, r=1.4)


def ic_escape(c, p):
    t = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    c.spline([(p[0] + 0.42 * np.cos(s), p[1] + 0.15 * np.sin(s)) for s in t], color="ink", width=0.6,
             closed=True, fill=tint("energy", 0.6))


def ic_limit(c, p):
    c.path([(p[0] - 0.4, p[1] - 0.2), (p[0] + 0.1, p[1] + 0.12)], color="ink", width=1.0)
    c.path([(p[0] + 0.1, p[1] - 0.26), (p[0] + 0.1, p[1] + 0.26)], color=KEY, width=1.6)


def ic_lab(c, p):
    c.rounded_rect(p[0] - 0.45, p[1] - 0.18, p[0] + 0.45, p[1] + 0.18, 0.05, color="muted", width=0.7,
                   fill=tint("water", 0.85))
    c.rounded_rect(p[0] - 0.18, p[1] - 0.18, p[0] + 0.18, p[1] + 0.18, 0.02, color="muted", width=0.6,
                   fill="white")


COL = [0.44, 1.365, 2.29, 3.215, 4.14]
STOPS = {
    "sizes": ((COL[0], 1.93), 1, "Elephant\\\\and mouse", ic_sizes),
    "surface": ((COL[1], 2.44), 2, "Surface\\\\and volume", ic_cube),
    "time": ((COL[1], 1.49), 3, "Diffusion\\\\takes time", ic_diffuse),
    "feed": ((COL[2], 1.93), 4, "What diffu-\\\\sion can feed", ic_feed),
    "escape": ((COL[3], 1.93), 5, "Cells that\\\\escape", ic_escape),
    "limits": ((COL[4], 1.93), 6, "The limits\\\\of the rule", ic_limit),
    "lab": ((COL[1], 0.44), 7, "The lab", ic_lab),
}


@figure("c1-02-chapter-map", size=(4.7, 3.0), aspect="auto",
        alt="A path with six stops. Elephant and mouse leads to two parallel stops, surface and volume, and "
            "diffusion time. The two meet at the largest fed cell. From there the path goes to cells that "
            "escape, and then to the limits of the rule. The lab hangs below the two parallel stops.")
def chapter_map(c):
    inches(c, 4.7, 3.0)
    for a, b in [("sizes", "surface"), ("sizes", "time"), ("surface", "feed"), ("time", "feed"),
                 ("feed", "escape"), ("escape", "limits"), ("time", "lab")]:
        link(c, STOPS[a][0], STOPS[b][0])
    for at, num, words, icon in STOPS.values():
        box(c, at, num, words, icon)
