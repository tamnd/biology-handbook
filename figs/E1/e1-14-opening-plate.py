"""E1, Chapter 14, fig:e1-14-opening-plate (index.md). Two sticklebacks of one species, with and without the spine on
the belly."""

from _e1_14 import CODE, lines, stickleback, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55


@figure("e1-14-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of two small fish seen from the side, one above the other. The upper fish, from the sea, has"
            " three spines on its back, bony plates along its side and one long spine that stands out from its belly."
            " The lower fish, from a lake, has the same spines on its back and a smooth belly with no spine. Labels"
            " read from the sea; from a lake; a spine on the belly; and no spine here.")
def plate(c):
    c.view(0, W, 0, H)
    stickleback(c, 0.95, 2.62, 3.55, belly=True, plates=True, width=1.0)
    stickleback(c, 0.95, 0.95, 3.55, belly=False, plates=False, width=1.0, body=tint("ink", 0.8))
    c.text((0.05, 3.3), "from the sea", pos="right", gap=0, color="mutedtext")
    c.text((0.05, 1.6), "from a lake", pos="right", gap=0, color="mutedtext")
    c.text((3.0, 1.86), "a spine on the belly", pos="right", gap=0)
    c.text((3.0, 0.28), "no spine here", pos="right", gap=0)
    c.segment((2.96, 0.32), (2.42, 0.54), color="muted", width=0.8)
