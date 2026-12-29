"""F11, Chapter 14, fig:two-hands, the milestone. Two hands and the two mirror forms of an amino acid.

The molecule is drawn as a Fischer projection: the two groups at the sides point to the reader (wedges), the two above and
below point away (dashes). With the acid group above and the side group below, the amino group on the left gives the
left-handed (L) form, the one of all known life.
"""

from _f11_14 import CODE, hand, mid, w  # noqa: F401
from bhb.figlib import figure, tint


def amino_acid(c, x, y, side):
    """side = -1: the amino group on the left, the left-handed form. side = 1: its mirror image."""
    r = 0.62
    for s in (-1, 1):                                            # toward the reader
        c.path([(x, y), (x + s * r * 0.72, y + 0.055), (x + s * r * 0.72, y - 0.055)], closed=True, color="ink", width=0.6,
               fill="ink")
        for k in range(6):                                       # away from the reader
            t = 0.14 + 0.055 * k
            h = 0.014 + 0.008 * k
            c.segment((x - h, y + s * t), (x + h, y + s * t), color="ink", width=1.0)
    c.circle((x, y), 0.1, color="ink", width=1.0, fill=tint("ink", 0.55))
    c.circle((x + side * r, y), 0.16, color="ink", width=1.0, fill=tint("accent", 0.55))
    c.circle((x - side * (r - 0.05), y), 0.1, color="ink", width=1.0, fill="white")
    for s, fill in ((1, tint("ink", 0.82)), (-1, tint("accent", 0.85))):
        c.circle((x, y + s * 0.58), 0.16, color="ink", width=1.0, fill=fill)


@figure("f11-14-two-hands", size=(w(1), 3.5), aspect="equal",
        alt="Two rows with a dashed mirror line down the middle. In the upper row stands a left hand on the left and a "
            "right hand on the right, and the thumbs point to each other. In the lower row stands an amino acid on each "
            "side: a carbon atom in the middle with four different groups, an acid group above, a side group below, an "
            "amino group and a hydrogen at the sides. The two are mirror images: the amino group points outward on both "
            "sides. The left one is labelled: left-handed, in all known life. The right one is labelled: right-handed, "
            "its mirror image.")
def two_hands(c):
    m = w(1) / 2
    c.segment((m, 0.42), (m, 3.2), color="muted", width=1.2, dash="dashed")
    mid(c, m, 3.33, "mirror", color="mutedtext")
    for s, name in ((-1, "left hand"), (1, "right hand")):
        hand(c, m + s * 0.92, 2.72, 0.76, side=-s)
        mid(c, m + s * 1.95, 2.7, name)
        x, y = m + s * 1.22, 1.3
        amino_acid(c, x, y, s)
        mid(c, x + s * 1.06, y, ["amino", "group"])
        mid(c, x - s * 0.62, y - 0.25, "hydrogen")
        mid(c, x + s * 0.55, y + 0.6, "acid group")
        mid(c, x + s * 0.55, y - 0.6, "side group")
    mid(c, m - 1.32, 0.2, ["left-handed form:", "in all known life"])
    mid(c, m + 1.32, 0.2, ["right-handed form:", "its mirror image"])
