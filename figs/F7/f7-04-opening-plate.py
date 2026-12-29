"""F7, Chapter 4, fig:f7-04-opening-plate. The door with three signs and the visitor."""

from _f7_04 import CODE, GLASS, SHADE, WALL, WOOD, box, flask, inch, person, rack, signs  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure(
    "f7-04-opening-plate",
    size=(5.29, 3.6),
    alt=(
        "A closed laboratory door with a window in its upper half stands in a corridor wall. Through the window you see "
        "a bench with a flask and a rack of tubes. Three signs hang beside the door, one above the other. The top sign "
        "shows a shield, the middle one shows a number in a frame, and the lowest one shows a list with two ticks and a "
        "small photograph of a person. A visitor with a bag stands in front of the door with one hand raised."
    ))
def opening_plate(c):
    inch(c)
    box(c, 0, 0.32, 5.2, 3.5, fill=WALL, color=WALL, width=0.2, layer=BACK)
    box(c, 0, 0, 5.2, 0.32, fill=SHADE, color=SHADE, width=0.2, layer=BACK)
    c.segment((0, 0.32), (5.2, 0.32), color="ink", width=1.0)
    box(c, 1.92, 0.32, 3.52, 3.3, fill="white", width=1.2)
    box(c, 2.0, 0.32, 3.44, 3.22, fill=WOOD, width=1.0)
    box(c, 2.18, 1.72, 3.26, 3.04, fill=GLASS, width=1.2)
    box(c, 2.19, 1.73, 3.25, 1.93, fill=tint("muted", 0.3), color="ink", width=0.8)
    flask(c, 2.47, 1.93, 1.2)
    rack(c, 3.0, 1.93, 0.95, 3)
    c.segment((2.1, 1.38), (2.36, 1.38), color="ink", width=3.4)
    c.circle((2.1, 1.38), 0.045, fill="ink", color="ink", width=0.5)
    signs(c, 3.86, (3.3, 2.4, 1.5), w=1.02, h=0.8, s=1.15)
    person(c, (1.0, 0.12), 2.05, arm=12)
    # the bag hangs from the other hand
    hx, hy = 1.0 - 0.13 * 2.05, 0.12 + 0.45 * 2.05
    c.path([(hx - 0.09, hy - 0.2), (hx, hy), (hx + 0.09, hy - 0.2)], color="ink", width=1.2)
    c.rounded_rect(hx - 0.2, hy - 0.52, hx + 0.2, hy - 0.2, 0.05, fill=tint("accent", 0.4), color="ink", width=1.0)
