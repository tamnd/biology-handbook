"""F11, Chapter 13, fig:one-map-two-uses. A street map helps an ambulance and a thief."""

from _f11_13 import CODE, NIGHT, STONE, box, hx, mid, street_map, w  # noqa: F401
from bhb.figlib import figure


def ambulance(c, x, y):
    """An ambulance from the side; its wheels stand at y and its middle is at x."""
    c.path([(x - 0.62, y + 0.12), (x + 0.24, y + 0.12), (x + 0.24, y + 0.74), (x - 0.62, y + 0.74)], closed=True,
           color="ink", width=1.0, fill="white")
    c.path([(x + 0.24, y + 0.12), (x + 0.62, y + 0.12), (x + 0.62, y + 0.36), (x + 0.5, y + 0.4), (x + 0.4, y + 0.64),
            (x + 0.24, y + 0.64)], closed=True, color="ink", width=1.0, fill="white")
    c.path([(x + 0.28, y + 0.4), (x + 0.45, y + 0.4), (x + 0.37, y + 0.59), (x + 0.28, y + 0.59)], closed=True,
           color="ink", width=0.7, fill=hx("CFE0EC"))
    for h in (0.24,):
        c.segment((x - 0.62, y + h), (x + 0.62, y + h), color="muted", width=2.2)
    m = x - 0.2
    c.segment((m - 0.12, y + 0.49), (m + 0.12, y + 0.49), color="ink", width=4.0)
    c.segment((m, y + 0.37), (m, y + 0.61), color="ink", width=4.0)
    box(c, x + 0.02, y + 0.74, x + 0.18, y + 0.81, fill=hx("8FB3D0"), width=0.8)
    for d in (-0.38, 0.38):
        c.circle((x + d, y + 0.12), 0.125, color="ink", width=1.0, fill=hx("3A3F46"))
        c.circle((x + d, y + 0.12), 0.05, color="ink", width=0.7, fill="white")


def shop(c, x, y):
    """A shop at night with a barred window; its floor is at y."""
    box(c, x - 0.68, y - 0.06, x + 0.68, y + 1.2, fill=NIGHT, width=0.8)
    c.circle((x + 0.46, y + 1.0), 0.09, color=hx("F3ECDF"), width=0.6, fill=hx("F3ECDF"))
    c.circle((x + 0.5, y + 1.03), 0.08, color=NIGHT, width=0.6, fill=NIGHT)
    box(c, x - 0.52, y - 0.0, x + 0.4, y + 0.72, fill=STONE, width=1.0)
    c.path([(x - 0.58, y + 0.72), (x + 0.46, y + 0.72), (x + 0.4, y + 0.84), (x - 0.52, y + 0.84)], closed=True,
           color="ink", width=1.0, fill=hx("9AA1AB"))
    box(c, x - 0.42, y + 0.2, x + 0.02, y + 0.58, fill=hx("F9E9B8"), width=0.8)
    for k in range(1, 5):
        c.segment((x - 0.42 + 0.088 * k, y + 0.2), (x - 0.42 + 0.088 * k, y + 0.58), color="ink", width=1.1)
    box(c, x + 0.12, y, x + 0.32, y + 0.5, fill=hx("6E7683"), width=0.8)
    c.circle((x + 0.28, y + 0.25), 0.014, color="ink", width=0.6, fill="white")


@figure("f11-13-one-map-two-uses", size=(w(1), 2.45), aspect="equal",
        alt="In the middle lies a street map with a grid of streets, a river and a bridge. An arrow to the left leads "
            "to an ambulance, with the words: help arrives sooner. An arrow to the right leads to a shop with a barred "
            "window at night, with the words: a thief finds a way in. Below the map stands: one map, true for both.")
def one_map_two_uses(c):
    street_map(c, 1.82, 0.72, 3.47, 2.12)
    mid(c, 2.645, 0.4, "one map, true for both")
    c.segment((1.76, 1.42), (1.44, 1.42), color="ink", width=1.8, arrow="->")
    c.segment((3.53, 1.42), (3.85, 1.42), color="ink", width=1.8, arrow="->")
    ambulance(c, 0.7, 1.02)
    shop(c, 4.57, 0.9)
    mid(c, 0.7, 0.58, ("help arrives", "sooner"))
    mid(c, 4.57, 0.58, ("a thief finds", "a way in"))
