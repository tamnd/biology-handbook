"""L1, Chapter 14, fig:l1-14-corridor-design. One block of the experiment with corridors in South Carolina, to scale from the sizes in Tewksbury and co-workers (2002).
The units are metres."""

from _l1_14 import CODE, CORE, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIDE, AWAY, LANE = 100.0, 150.0, 25.0
FIELD = tint("wall", 0.75)


def area(pts):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2


def winged(y):
    """The clearing with its middle at (0, y) and two wings of 75 by 25 metres."""
    h, t = SIDE / 2, LANE / 2
    return [(-h, y - h), (h, y - h), (h, y - t), (h + 75, y - t), (h + 75, y + t), (h, y + t), (h, y + h), (-h, y + h), (-h, y + t),
            (-h - 75, y + t), (-h - 75, y - t), (-h, y - t)]


@figure("l1-14-corridor-design", size=(w(0.95), 3.55), aspect="equal",
        alt="A plan of one block to scale, with a scale bar of 100 metres. A pale square clearing of 100 by 100 "
            "metres lies in the middle of dark pine forest. Four clearings lie around it at a distance of 150 "
            "metres. The one on the right is joined to the middle by a lane 25 metres wide. The one at the top "
            "and the one at the bottom have two short dead-end wings each. The one on the left is a rectangle, "
            "longer at the back by 37.5 metres. Words name the four kinds: middle, joined, winged and "
            "rectangular.")
def corridor_design(c):
    h, far = SIDE / 2, SIDE / 2 + AWAY
    c.view(-480, 480, -342, 342)
    slab(c, -480, 480, -342, 342, CORE, edge="ink", width=0.8)
    t = LANE / 2
    joined = [(-h, -h), (h, -h), (h, -t), (far, -t), (far, -h), (far + SIDE, -h), (far + SIDE, h), (far, h), (far, t), (h, t), (h, h),
              (-h, h)]
    left = [(-far - 137.5, -h), (-far, -h), (-far, h), (-far - 137.5, h)]
    top, low = winged(far + h), winged(-far - h)
    assert area(top) == area(low) == area(left) == area(joined) - SIDE ** 2 == 13750
    for pts in (joined, left, top, low):
        c.polygon(pts, fill=FIELD, color="ink", width=0.8)
    words(c, 0, 0, "middle")
    words(c, far + h, 0, "joined")
    words(c, 0, far + h, "winged")
    words(c, 0, -far - h, "winged")
    words(c, -far - 68.75, 0, "rectangular")
    slab(c, 225, 455, -325, -262, "white", edge=None)
    c.segment((240, -293), (340, -293), color="ink", width=1.8)
    words(c, 340, -293, "100 m", pos="right", gap=4)
