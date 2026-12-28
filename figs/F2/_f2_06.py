"""Helpers shared by the figures of F2, Chapter 6, "Water"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

WATER = "water"            # the blue of the biology kit, for water
OIL = "membrane"           # the ochre of the biology kit, for oily things


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def water_molecule(c, at, r=0.06, angle=0.0, color=WATER, marks=False):
    """A bent water molecule: one oxygen of radius r and two hydrogens, which point in the direction `angle`
    (degrees), so the oxygen end points the other way. With marks=True the oxygen has a minus and each hydrogen a
    plus. Returns the two hydrogen centres."""
    from bhb.figlib import tint
    ways = [math.radians(angle + s * 52) for s in (1, -1)]     # half the H-O-H angle, about 104 degrees
    hs = [(at[0] + 1.9 * r * math.cos(a), at[1] + 1.9 * r * math.sin(a)) for a in ways]
    for h in hs:
        c.segment(at, h, color=color, width=1.0)
    c.circle(at, r, fill=tint(color, 0.3), color=color, width=0.6)
    for h in hs:
        c.circle(h, r * 0.62, fill=tint(color, 0.75), color=color, width=0.5)
    if marks:
        c.label(at, "-", pos="center")
        for h in hs:
            c.label(h, "+", pos="center")
    return hs


def facing(c, at, p, sign, r=0.06):
    """A water at `at` that turns towards an ion at p: its oxygen to a positive ion, its hydrogens to a negative one."""
    away = math.degrees(math.atan2(at[1] - p[1], at[0] - p[0]))
    water_molecule(c, at, r=r, angle=away if sign == "+" else away + 180)


def shell(c, p, sign, n=6, far=0.3, r=0.06, start=20):
    """n waters around the ion at p, all turned to it, their oxygens at the distance `far`."""
    for k in range(n):
        a = math.radians(start + 360 * k / n)
        facing(c, (p[0] + far * math.cos(a), p[1] + far * math.sin(a)), p, sign, r)


def ion_ball(c, centre, r, sign):
    """A ball for an ion, marked with its sign; positive ions and negative ions have their own colours."""
    from bhb.figlib import tint
    color = "signal" if sign == "+" else "protein"
    c.circle(centre, r, color=color, width=0.9, fill=tint(color, 0.7))
    c.label(centre, sign, pos="center")


def strider(c, at, s=1.0, bed=0.3):
    """A water strider on the surface at `at` (the middle of it), 2.5 s wide: a long thin body held clear of the
    water, and six legs, each with its foot in a dimple of the surface."""
    from bhb.figlib import tint
    x0, y0 = at
    feet = [-1.05, -0.62, -0.25, 0.42, 0.72, 1.08]
    top = lambda x: -0.09 * sum(math.exp(-(((x - f) / 0.075) ** 2)) for f in feet)
    put = lambda x, y: (x0 + s * x, y0 + s * y)
    skin = [put(-1.25 + 0.0125 * k, top(-1.25 + 0.0125 * k)) for k in range(201)]
    c.polygon(skin + [put(1.25, -bed), put(-1.25, -bed)], color=None, fill=tint(WATER, 0.75))
    c.curve(skin, color=WATER, width=1.3)
    for f, hip, knee in zip(feet, (-0.12, -0.02, 0.2, 0.2, 0.28, 0.12), (-0.62, -0.38, -0.05, 0.36, 0.5, 0.66)):
        c.polyline([put(hip, 0.36), put(knee, 0.52), put(f, -0.07)], width=1.1)
    c.spline([put(-0.5, 0.36), put(-0.2, 0.42), put(0.3, 0.42), put(0.42, 0.36), put(0.3, 0.3), put(-0.2, 0.31)],
             closed=True, fill="ink", width=0.6)
    c.circle(put(0.47, 0.37), 0.06 * s, fill="ink", color="ink", width=0.5)


def fish(c, at, s=0.3, color="ink"):
    """A fish of the length s that swims to the right."""
    from bhb.figlib import tint
    put = lambda x, y: (at[0] + s * x, at[1] + s * y)
    c.spline([put(0.5, 0.0), put(0.25, 0.17), put(-0.05, 0.16), put(-0.3, 0.03), put(-0.52, 0.17), put(-0.45, 0.0),
              put(-0.52, -0.17), put(-0.3, -0.03), put(-0.05, -0.16), put(0.25, -0.17)], closed=True, color=color,
             width=0.8, fill=tint(color, 0.6))
    c.circle(put(0.32, 0.05), 0.03 * s, color=None, fill=color)


def flame(c, at, s=1.0):
    """A small flame of the height 0.2 s that stands on `at`."""
    from bhb.figlib import tint
    c.spline([(at[0] + s * x, at[1] + s * y) for x, y in ((0, 0), (0.06, 0.06), (0.0, 0.2), (-0.06, 0.06))], closed=True,
             color="accent", width=0.8, fill=tint("accent", 0.5))
