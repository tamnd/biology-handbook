"""A1, Chapter 9, fig:a1-09-tun-strip (section 5). From a bear to a tun and back in four steps. One unit is one inch, and 0.1 mm is 1.05 inches:
the active animal is 0.15 mm long and the tun 0.10 mm."""

from _a1_09 import WATER, bear, drop, tun, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.95
S = 10.5  # inches for each mm
FLOOR = -0.42


def ground(c, film=None):
    """The floor, and a film of water with its surface at the height `film` above the floor."""
    if film:
        c.polygon([(-1.25, FLOOR), (1.25, FLOOR), (1.25, FLOOR + film), (-1.25, FLOOR + film)], fill=WATER, color=None)
        c.spline([(-1.25, FLOOR + film), (-0.7, FLOOR + film + 0.015), (0.0, FLOOR + film), (0.7, FLOOR + film + 0.015), (1.25, FLOOR + film)], color="muted", width=1.0)
    c.segment((-1.25, FLOOR), (1.25, FLOOR), color="ink", width=1.0)


@figure("a1-09-tun-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels show one water bear. Active: it walks in a film of water, long, with its legs out. Drawing in: the film is lower, the body is shorter and the "
            "legs are half pulled in. Tun: no film, a small barrel with folds and no legs to be seen. Water again: drops fall, the film is back, and the body is half long again "
            "with short legs.")
def tun_strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.28, 1.28, -0.48, 0.62)
    s = 0.15 * S
    ground(a, 0.90)
    bear(a, 0, FLOOR + 0.325 * s, s, edge="accent", width=1.1)
    a.caption = "active"
    ground(b, 0.42)
    bear(b, 0, FLOOR + 0.215 * s, s, long=0.84, legs=0.45, edge="accent", width=1.1)
    b.caption = "drawing in"
    ground(d)
    tun(d, 0, FLOOR + 0.335 * 0.10 * S, 0.10 * S, edge="accent", width=1.1)
    d.caption = "tun"
    ground(e, 0.62)
    bear(e, 0, FLOOR + 0.215 * s, s, long=0.86, legs=0.45, edge="accent", width=1.1)
    for x, y in ((-0.95, 0.42), (-0.55, 0.52), (0.62, 0.50), (0.98, 0.38)):
        drop(e, x, y)
    e.caption = "water again"
