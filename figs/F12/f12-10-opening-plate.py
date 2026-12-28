"""F12, Chapter 10, fig:f12-10-opening-plate (index.md). The living room of the house at dusk, seen from beside the lamp."""

from _f12_10 import DARK, FAINT, RED, box, cat, closed, dog, line, oval, plant, put, tint, w
from bhb.figlib import figure

W, H = w(1), 3.25
FLOOR = 0.92
WALL = tint("#D9B66A", 0.72)
GLOW = tint("#E8C97A", 0.72)
WOOD = tint("#8A6A48", 0.50)


def moth(c, x, y):
    for m in (1, -1):
        c.polygon([(x + m * a, y + b) for a, b in closed((0.0, 0.03), (0.10, 0.09), (0.15, 0.03), (0.07, -0.03))], fill="white", color="ink", width=0.7)
        c.polygon([(x + m * a, y + b) for a, b in closed((0.0, 0.0), (0.07, -0.02), (0.08, -0.09), (0.02, -0.07))], fill="white", color="ink", width=0.7)
        line(c, (x, y + 0.05), (x + m * 0.03, y + 0.10), (x + m * 0.07, y + 0.12), width=0.6)
    c.polygon(oval(x, y, 0.018, 0.065, 16), fill="ink", color=None)


@figure("f12-10-opening-plate", size=(W, H), aspect="equal",
        alt="A living room at dusk, seen from beside the lamp. On the left a window with a dark blue sky, a thin moon and a potted plant on the sill. In the middle, on the lit wall, sits a moth. "
            "On the right an open doorway to a dark hall. In the doorway sits a cat, dark against the dark, and its two eyes shine. In front lies a dog with its head up and one ear raised.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon(box(0, FLOOR, W, H), fill=WALL, color=None)
    c.polygon(oval(2.45, 2.10, 1.05, 0.98, 60), fill=GLOW, color=None)
    c.polygon(oval(2.45, 2.10, 0.70, 0.66, 60), fill=tint("#E8C97A", 0.84), color=None)
    c.polygon(box(0, 0, W, FLOOR), fill=tint("#8A6A48", 0.66), color=None)
    for x0, x1 in ((0.55, -0.10), (1.55, 1.15), (2.55, 2.45), (3.55, 3.75), (4.55, 5.05)):
        c.path([(x0, FLOOR), (x1, 0)], color=tint("#8A6A48", 0.35), width=0.8)
    c.polygon(box(0, FLOOR, 3.62, FLOOR + 0.10), fill=WOOD, color="ink", width=0.7)
    c.polygon(box(5.02, FLOOR, W, FLOOR + 0.10), fill=WOOD, color="ink", width=0.7)
    # the window
    c.polygon(box(0.22, 1.52, 1.44, 2.98), fill=tint("#8A6A48", 0.30), color="ink", width=1.0)
    c.polygon(box(0.32, 1.62, 1.34, 2.88), fill="#3C5880", color="ink", width=0.8)
    c.polygon([(0.32, 1.62), (1.34, 1.62), (1.34, 1.92), (1.16, 1.92), (1.16, 2.06), (0.98, 2.06), (0.98, 1.86), (0.70, 1.86), (0.70, 1.98), (0.50, 2.10), (0.32, 1.98)], fill="#24344E", color=None)
    c.polygon(closed((1.12, 2.70), (1.19, 2.62), (1.17, 2.50), (1.08, 2.44), (1.13, 2.53), (1.14, 2.62), n=6), fill="#F3E7B8", color=None)
    c.path([(0.83, 1.62), (0.83, 2.88)], color=tint("#8A6A48", 0.30), width=3.4)
    c.polygon(box(0.12, 1.42, 1.54, 1.54), fill=WOOD, color="ink", width=0.9)
    plant(c, 0.52, 1.54, 1.55)
    # the doorway with the dark hall
    c.polygon(box(3.62, FLOOR - 0.02, 5.02, 3.08), fill=tint("#8A6A48", 0.30), color="ink", width=1.0)
    c.polygon(box(3.76, FLOOR - 0.02, 4.88, 2.95), fill=DARK, color="ink", width=0.8)
    cat(c, put(4.32, FLOOR + 0.02, 1.22), fill="#6E3324", edge="#24191A", eyes="#D9F09A", nose="#24191A")
    moth(c, 2.52, 2.42)
    # a rug and the dog
    c.polygon(oval(1.98, 0.36, 1.72, 0.27, 60), fill=FAINT, color="ink", width=0.7)
    c.polygon(oval(1.98, 0.36, 1.58, 0.22, 60), fill=None, color="muted", width=0.7)
    dog(c, put(1.92, 0.34, 1.02), fill=RED)
