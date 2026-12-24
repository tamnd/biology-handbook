"""F1, Chapter 11, fig:opening-plate. The bacteria you carry, about 38 trillion, set beside your own cells, about 30

trillion, drawn as two columns of blocks. Most of your own cells, the shaded blocks, are red blood cells. Counts from
Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, block_column, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-11-opening-plate", size=(w(1), 2.7), aspect="auto",
        alt="Two columns of small blocks. The left column has thirty-eight blocks, labelled bacteria, the passengers."
            " The right column has thirty blocks, labelled human cells, and the lower twenty-five of them are shaded"
            " and labelled red blood cells. A line between the columns reads about the same height. The bacteria you"
            " carry are about as many as your own cells, not ten times as many, and most of your own cells are tiny"
            " red blood cells.")
def opening_plate(c):
    step = 1.0
    block_column(c, 18, 30, 0, 38, step=step)
    block_column(c, 54, 66, 0, 30, shaded=25, step=step)

    c.text((24, -2.5), "bacteria", pos="below", size="footnotesize")
    c.text((24, -5.0), "about 38 trillion", pos="below", size="footnotesize", color="mutedtext")
    c.text((60, -2.5), "human cells", pos="below", size="footnotesize")
    c.text((60, -5.0), "about 30 trillion", pos="below", size="footnotesize", color="mutedtext")
    c.text((60, 11.5), "shaded: red blood cells, about 84 per cent", pos="above", size="footnotesize", color="mutedtext")

    c.segment((31, 32), (53, 30), color="muted", width=1.0)
    c.text((42, 34.5), "about the same height", pos="above", size="footnotesize")
