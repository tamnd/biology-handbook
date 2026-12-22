"""C1, Chapter 2, fig:chapter-map. The path of the chapter: from the elephant and the mouse to the limits of the
rule, with the lab hanging below. No scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, KEY, crooked  # noqa: F401

HW, HH = 2.1, 1.0       # half width and half height of a box


def box(c, at, num, lines, icon):
    """A rounded box of the path with its section number, its title over one or two lines, and a small icon."""
    x, y = at
    c.rounded_rect(x - HW, y - HH, x + HW, y + HH, 0.3, color="ink", width=1.0, fill=tint(LIVING, 0.88))
    c.circle((x - HW + 0.35, y + HH - 0.35), 0.3, color="ink", width=0.8, fill="white")
    c.label((x - HW + 0.35, y + HH - 0.35), str(num), pos="center", size="footnotesize")
    for i, line in enumerate(lines):
        c.text((x + 0.2, y + 0.25 - 0.5 * i), line, pos="center", size="footnotesize")
    icon(c, (x + 0.2, y - HH + 0.42))


def link(c, a, b):
    """An arrow from the edge of box a toward box b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    d = d / np.hypot(*d)
    c.path([a + d * np.array([HW, HH]) * 0.9, b - d * np.array([HW, HH]) * 1.05], color="muted",
           width=1.0, arrow="->")


def ic_sizes(c, p):
    c.circle((p[0] - 0.3, p[1]), 0.22, color="ink", width=0.6, fill=tint(LIVING, 0.6))
    c.circle((p[0] + 0.3, p[1]), 0.12, color="ink", width=0.6, fill=tint(LIVING, 0.6))


def ic_cube(c, p):
    c.polygon([(p[0] - 0.25, p[1] - 0.2), (p[0] + 0.15, p[1] - 0.2), (p[0] + 0.15, p[1] + 0.2),
               (p[0] - 0.25, p[1] + 0.2)], color="ink", width=0.6, fill="white")


def ic_diffuse(c, p):
    crooked(c, (p[0] - 0.4, p[1]), (p[0] + 0.4, p[1]), color=KEY, width=0.8, steps=6, wobble=0.14, seed=1)


def ic_feed(c, p):
    c.circle(p, 0.26, color="ink", width=0.6, fill=tint(LIVING, 0.6))
    c.point(p, color=KEY, r=1.2)


def ic_escape(c, p):
    t = np.linspace(0, 2 * np.pi, 30)
    c.spline([(p[0] + 0.32 * np.cos(s), p[1] + 0.12 * np.sin(s)) for s in t], color="ink", width=0.6,
             closed=True, fill=tint("energy", 0.6))


def ic_limit(c, p):
    c.path([(p[0] - 0.3, p[1] - 0.18), (p[0] + 0.3, p[1] + 0.18)], color=KEY, width=1.4)


def ic_lab(c, p):
    c.rounded_rect(p[0] - 0.32, p[1] - 0.14, p[0] + 0.32, p[1] + 0.14, 0.05, color="muted", width=0.7,
                   fill=tint("water", 0.85))


STOPS = {
    "sizes": ((0, 0), 1, ["Elephant", "and mouse"], ic_sizes),
    "surface": ((5.4, 2.4), 2, ["Surface", "and volume"], ic_cube),
    "time": ((5.4, -2.4), 3, ["Diffusion", "takes time"], ic_diffuse),
    "feed": ((11.0, 0), 4, ["What diffusion", "can feed"], ic_feed),
    "escape": ((16.8, 0), 5, ["Cells that", "escape"], ic_escape),
    "limits": ((22.6, 0), 6, ["The limits", "of the rule"], ic_limit),
    "lab": ((5.4, -6.0), 7, ["The lab"], ic_lab),
}


@figure("c1-02-chapter-map", size=(4.7, 3.0), aspect="auto",
        alt="A path with six stops. Elephant and mouse leads to two parallel stops, surface and volume, and "
            "diffusion time. The two meet at the largest fed cell. From there the path goes to cells that "
            "escape, and then to the limits of the rule. The lab hangs below the two parallel stops.")
def chapter_map(c):
    for a, b in [("sizes", "surface"), ("sizes", "time"), ("surface", "feed"), ("time", "feed"),
                 ("feed", "escape"), ("escape", "limits"), ("time", "lab")]:
        link(c, STOPS[a][0], STOPS[b][0])
    for at, num, lines, icon in STOPS.values():
        box(c, at, num, lines, icon)
