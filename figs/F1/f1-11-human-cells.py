"""F1, Chapter 11, fig:human-cells. The body sorted two ways. By number, red blood cells are about 84 per cent of
your cells and everything else a sliver. By mass, muscle, fat and bone dominate and red cells shrink to a few per
cent. Both pictures are true and answer different questions. Counts from Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


H = 1.9           # inches for 100 per cent
YBASE = 0.38
BY_NUMBER = [("red blood cells,", "84 per cent", 84, 0.5), ("all other cells,", "16 per cent", 16, 0.88)]
BY_MASS = [("red blood cells, 3 per cent", "", 3, 0.5), ("muscle,", "40 per cent", 40, 0.65), ("fat,", "20 per cent", 20, 0.78),
           ("bone and the rest,", "37 per cent", 37, 0.9)]


@figure("f1-11-human-cells", size=(w(0.95), 2.35), aspect="equal",
        alt="Two stacked bars for a reference man. The left bar, labelled by number, is almost all one shade,"
            " red blood cells at about eighty-four per cent, with one smaller block at the top for all other"
            " cells. The right bar, labelled by mass, is almost the reverse: a large block of muscle, then fat,"
            " then bone and the rest, with red blood cells now only a few per cent at the bottom. The picture"
            " shows that red blood cells rule the body by number but are a small part of it by weight, while"
            " muscle rules by weight but is almost absent by number.")
def human_cells(c):
    # the unit of the canvas is one inch
    for xl, segments, title in ((0.25, BY_NUMBER, "by number"), (2.7, BY_MASS, "by mass")):
        y, xr = YBASE, xl + 0.6
        for name, share, pct, shade in segments:
            h = pct / 100.0 * H
            c.polygon([(xl, y), (xr, y), (xr, y + h), (xl, y + h)], color="ink", width=0.9, fill=tint("ink", shade))
            for words, up in ((name, 0.09), (share, -0.09)) if share else ((name, 0),):
                c.text((xr + 0.1, y + h / 2 + up), "\\strut " + words, pos="right", size="footnotesize",
                       color="mutedtext", gap=0)
            y += h
        c.text((xl + 0.3, 0.2), "\\strut " + title, pos="center", size="footnotesize")
