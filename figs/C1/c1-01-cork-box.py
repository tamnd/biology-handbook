"""C1, Chapter 1, fig:cork-box. Why Hooke's huge count is only small boxes in an ordinary space. A cube of one

millimetre, a grid of cork cells, and a call-out that magnifies one row. Lengths in micrometres.
"""

import math

from _c1_01 import CODE, hexagon, w  # noqa: F401
from bhb.figlib import figure, tint

CELL = 50                                      # a cork cell is about 50 micrometres across (text)
PER_EDGE = 1000 // CELL                         # boxes along one edge of a cube of 1 mm
assert PER_EDGE == 20 and PER_EDGE ** 3 == 8000
HOOKE = 1259712000                              # Hooke's count in a cubic inch (hooke1665)
assert 1080 ** 3 == HOOKE                       # about 1080 cells to the inch


@figure("c1-01-cork-box", size=(w(0.65), 3.2),
        alt="A see-through cube one millimetre on a side, drawn with a grid of about twenty boxes along each edge. A"
            " call-out magnifies one row to show single cork cells, each about fifty micrometres across; one cell is in"
            " the accent colour. The counts are printed: about eight thousand boxes in the cube, and about a thousand"
            " million in a cubic inch.")
def cork_box(c):
    s, d = 4.0, 1.5                             # the side of the front face, and the depth offset of the cube
    o = (0.0, 0.0)
    front = [o, (o[0] + s, o[1]), (o[0] + s, o[1] + s), (o[0], o[1] + s)]
    c.polygon(front, color="ink", width=1.4)
    c.polygon([(o[0], o[1] + s), (o[0] + d, o[1] + s + d), (o[0] + s + d, o[1] + s + d),
               (o[0] + s, o[1] + s)], color="muted", width=1.0)
    c.polygon([(o[0] + s, o[1]), (o[0] + s + d, o[1] + d), (o[0] + s + d, o[1] + s + d),
               (o[0] + s, o[1] + s)], color="muted", width=1.0)
    for i in range(1, PER_EDGE):                      # a grid on the front face, to suggest the many boxes
        c.segment((o[0] + i * s / PER_EDGE, o[1]), (o[0] + i * s / PER_EDGE, o[1] + s), color="light", width=0.4)
        c.segment((o[0], o[1] + i * s / PER_EDGE), (o[0] + s, o[1] + i * s / PER_EDGE), color="light", width=0.4)
    c.text((o[0] + s / 2, o[1] - 0.05), r"1\ \mathrm{mm}", pos="below", math=True)

    # a call-out that magnifies one row into single cork cells
    ring = (o[0] + 2.0, o[1] + 1.0)
    c.circle(ring, 0.35, color="ink", width=0.9)
    cx, cy = 7.2, 2.6
    c.segment((ring[0] + 0.35, ring[1] + 0.2), (cx - 1.0, cy - 0.6), color="muted", width=0.6)
    r = 0.6
    for k, dx in ((0, -1.0), (2, 1.0), (1, 0.0)):         # the marked cell last, over its neighbours
        col = "accent" if k == 1 else "ink"
        c.polygon(hexagon(cx + dx * math.sqrt(3) * r, cy, r), color=col, width=1.6 if k == 1 else 0.8)
    c.region(hexagon(cx, cy, r), k=0.9)
    c.text((cx, cy - r - 0.15), "about 50 µm", pos="below")
    c.text((cx, cy + r + 0.2), "one cork cell", pos="above")

    # the two counts
    c.text((o[0] + s / 2, -0.75), "about 8000 in a cube of 1 mm", pos="below")
    c.text((o[0] + s / 2, -1.2), "1,259,712,000 in a cubic inch (Hooke)", pos="below")
