"""F1, Chapter 11, fig:opening-plate. The bacteria you carry, about 38 trillion, set beside your own cells, about 30
trillion, drawn as two columns of blocks. Most of your own cells, the shaded blocks, are red blood cells. Counts from
Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-11-opening-plate", size=(w(1), 2.75), aspect="equal",
        alt="Two columns of small blocks stand side by side. The left column holds thirty-eight blocks labelled"
            " bacteria, the passengers. The right column holds thirty blocks labelled human cells, and most of"
            " those blocks, about twenty-five of the thirty, are shaded in a separate colour and labelled red"
            " blood cells. A line between the two columns reads about the same height. The picture shows that"
            " the bacteria you carry are about as many as your own cells, not ten times as many, and that most"
            " of your own cells are tiny red blood cells.")
def opening_plate(c):
    # the unit of the canvas is one inch
    step = 0.057
    for x, n, shaded, name, count in ((0.65, 38, 0, "bacteria", "about 38 trillion"),
                                      (3.05, 30, 25, "human cells", "about 30 trillion")):
        for i in range(n):
            y = 0.5 + i * step
            c.polygon([(x - 0.45, y), (x + 0.45, y), (x + 0.45, y + 0.04), (x - 0.45, y + 0.04)], color="ink", width=0.5,
                      fill=tint("ink", 0.45 if i < shaded else 0.92))
        c.text((x, 0.33), "\\strut " + name, pos="center", size="footnotesize")
        c.text((x, 0.14), "\\strut " + count, pos="center", size="footnotesize", color="mutedtext")
    c.segment((1.16, 0.5 + 38 * step), (2.54, 0.5 + 30 * step), color="muted", width=0.9, dash="dashed")
    c.text((1.85, 1.98), "\\strut about the", pos="center", size="footnotesize")
    c.text((1.85, 1.8), "\\strut same height", pos="center", size="footnotesize")
    c.path([(3.55, 0.5), (3.62, 0.5), (3.62, 0.48 + 25 * step), (3.55, 0.48 + 25 * step)], color="muted", width=0.8)
    for k, words in enumerate(("shaded:", "red blood cells,", "about 84 per cent")):
        c.text((3.7, 1.38 - 0.18 * k), "\\strut " + words, pos="right", size="footnotesize", color="mutedtext", gap=0)
