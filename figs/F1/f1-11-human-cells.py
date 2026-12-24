"""F1, Chapter 11, fig:human-cells. The body sorted two ways. By number, red blood cells are about 84 per cent of

your cells and everything else a sliver. By mass, muscle, fat and bone dominate and red cells shrink to a few per
cent. Both pictures are true and answer different questions. Counts from Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

H = 72.0          # units for 100 per cent
YBASE = 8

BY_NUMBER = [("red blood cells, 84 per cent", 84, 0.5), ("all other cells, 16 per cent", 16, 0.88)]
BY_MASS = [("muscle, 40 per cent", 40, 0.6), ("fat, 20 per cent", 20, 0.78),
           ("bone and rest, 37 per cent", 37, 0.9), ("red cells, 3 per cent", 3, 0.5)]


@figure("f1-11-human-cells", size=(w(0.85), 2.4), aspect="auto",
        alt="Two stacked bars for a reference man. The left bar, by number, is almost all one shade, red blood cells"
            " at about eighty-four per cent, with a small block for all other cells on top. The right bar, by mass,"
            " is the reverse: a large block of muscle, then fat, then bone and the rest, with red blood cells only a"
            " few per cent at the bottom. Red blood cells rule the body by number but are a small part of it by"
            " weight, while muscle rules by weight but is almost absent by number.")
def human_cells(c):
    def stack(xl, xr, segments, title):
        y = YBASE
        for label, pct, shade in segments:
            h = pct / 100.0 * H
            c.rounded_rect(xl, y, xr, y + h, 0.6, color="ink", width=0.9, fill=tint("ink", shade))
            c.text((xr + 2, y + h / 2), label, pos="right", size="footnotesize", color="mutedtext")
            y += h
        c.text(((xl + xr) / 2, YBASE - 3), title, pos="below", size="footnotesize")

    stack(20, 32, BY_NUMBER, "by number")
    stack(60, 72, BY_MASS, "by mass")
