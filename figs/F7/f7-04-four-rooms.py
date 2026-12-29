"""F7, Chapter 4, fig:f7-04-four-rooms. What a room does with air, door, waste and clothes, in four rooms."""

from _f7_04 import CODE, GLASS, PAPER, SHADE, WOOD, bin_, box, card, coat, door, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

HIGH = 1.5


def room(c, x, w, y=0.0, h=HIGH, fill="white"):
    box(c, x, y, x + w, y + h, fill=fill, width=1.8, layer=BACK)


def cupboard(c, x, y=0.0):
    """A closed cupboard for work: a box on legs with a glass front."""
    box(c, x - 0.17, y + 0.36, x + 0.17, y + 0.74, fill=GLASS)
    c.segment((x - 0.17, y + 0.45), (x + 0.17, y + 0.45), color="ink", width=0.8)
    for u in (-0.14, 0.14):
        c.segment((x + u, y), (x + u, y + 0.36), color="ink", width=1.2)


def filt(c, x, y):
    """A filter that sits on the roof line y."""
    box(c, x - 0.12, y - 0.06, x + 0.12, y + 0.08, fill="white")
    for u in (-0.08, -0.03, 0.02, 0.07):
        c.segment((x + u - 0.02, y - 0.06), (x + u + 0.03, y + 0.08), color="ink", width=0.7)


def flow(c, p, q):
    c.arrow(p, q, color="accent", width=1.5)


@figure(
    "f7-04-four-rooms",
    size=(5.29, 3.0),
    alt=(
        "Four rooms side by side, seen from the front, numbered 1 to 4. Room 1 has one door, a coat on a hook inside the "
        "room and a bin with a lid. Room 2 has the same, and a sign on the door and a closed cupboard for work. Room 3 "
        "has two doors with a small space between them, and an arrow shows air flowing in and out through a filter in "
        "the roof. Room 4 stands inside a second wall: two doors, a shower between them, a change of clothes, and "
        "filters for the air on both sides."
    ))
def four_rooms(c):
    inch(c)
    c.segment((-0.04, 0), (5.26, 0), color="ink", width=1.0)
    # room 1
    room(c, 0, 0.84)
    door(c, 0.04, 0.0)
    coat(c, 0.62, 1.3)
    bin_(c, 0.62, 0.0)
    # room 2
    x = 0.94
    room(c, x, 1.14)
    door(c, x + 0.04, 0.0)
    box(c, x + 0.1, 0.42, x + 0.24, 0.6, fill=PAPER, width=0.7)
    coat(c, x + 0.5, 1.3)
    bin_(c, x + 0.5, 0.0)
    cupboard(c, x + 0.9)
    # room 3
    x = 2.18
    room(c, x, 1.28)
    c.segment((x + 0.4, 0), (x + 0.4, HIGH), color="ink", width=1.4)
    door(c, x + 0.05, 0.0, 0.2)
    door(c, x + 0.44, 0.0, 0.2)
    coat(c, x + 0.22, 1.3, 0.72)
    bin_(c, x + 0.8, 0.0, 0.9)
    cupboard(c, x + 1.07)
    filt(c, x + 0.98, HIGH)
    flow(c, (x - 0.02, 0.88), (x + 0.62, 0.88))
    flow(c, (x + 0.98, 1.08), (x + 0.98, 1.86))
    # room 4: a room in a second wall
    x = 3.56
    room(c, x, 1.7, 0, 1.72, fill=tint("muted", 0.86))
    room(c, x + 0.09, 1.52, 0, 1.6)
    for u in (0.42, 0.74):
        c.segment((x + u, 0), (x + u, 1.6), color="ink", width=1.4)
    door(c, x + 0.12, 0.0, 0.17)
    door(c, x + 0.78, 0.0, 0.17)
    coat(c, x + 0.25, 1.4, 0.6)
    coat(c, x + 0.96, 1.4, 0.6, fill="#8FCBB0")
    # the shower
    c.path([(x + 0.7, 0.86), (x + 0.7, 1.1), (x + 0.58, 1.1)], color="ink", width=1.2)
    c.polyline([(x + 0.54, 1.1), (x + 0.62, 1.1), (x + 0.65, 1.04), (x + 0.51, 1.04)], closed=True, fill="ink", color="ink", width=0.5)
    for u in (0.52, 0.58, 0.64):
        for v in (0.94, 0.74, 0.54):
            c.segment((x + u, v), (x + u, v - 0.1), color="#4F93C4", width=1.1)
    bin_(c, x + 1.1, 0.0, 0.8)
    cupboard(c, x + 1.38)
    filt(c, x + 1.16, 1.66)
    filt(c, x + 1.46, 1.66)
    flow(c, (x + 1.16, 1.98), (x + 1.16, 1.38))
    flow(c, (x + 1.46, 1.38), (x + 1.46, 1.98))
    for n, u in enumerate((0.42, 1.51, 2.82, 4.41)):
        c.text((u, -0.17), r"\textbf{" + str(n + 1) + "}")
    # what to look for
    y = -0.62
    flow(c, (0.12, y), (0.5, y))
    say(c, 0.56, y, "air", pos="right", gap=0)
    door(c, 1.36, y - 0.19, 0.17, 0.38)
    say(c, 1.62, y, "door", pos="right", gap=0)
    bin_(c, 2.72, y - 0.15)
    say(c, 2.93, y, "waste", pos="right", gap=0)
    coat(c, 4.0, y + 0.21, 0.8)
    say(c, 4.23, y, "clothes", pos="right", gap=0)
