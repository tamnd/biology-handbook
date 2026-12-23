"""F2, Chapter 15, fig:acid-into-water-vs-buffer. Add acid: water crashes, the buffer holds, then runs out."""

import math

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-15-acid-into-water-vs-buffer", size=(w(0.85), 2.7), aspect="auto",
        alt="A graph with the amount of strong acid added along the bottom and pH up the side, from 2 at the bottom"
            " to 12 at the top. Two curves start together near pH 7 on the left. The curve for pure water, drawn as a"
            " thin line, drops steeply and at once towards pH 2. The curve for the buffer, drawn as a thick line,"
            " stays nearly flat across most of the width, close to its starting pH, then bends down sharply near the"
            " right where its reserve runs out. A shaded band marks the flat stretch, labelled the buffer holds here."
            " The curves are schematic, to show the shape.")
def acid_into_water_vs_buffer(c):
    c.axes(0, 10, 2, 12, xlabel=r"\text{strong acid added}", ylabel=r"\mathrm{pH}",
           xticks=(), yticks=(2, 7, 12))
    # the flat band the buffer holds
    c.region([(0, 6.2), (7, 6.2), (7, 7.4), (0, 7.4)], color="accent", k=0.18)
    c.text((3.3, 6.8), "the buffer holds here", pos="center", size="footnotesize", color="mutedtext")
    # pure water: a steep drop
    c.function(lambda x: 2 + 5 * math.exp(-2.6 * x), 0, 10, n=160, color="ink", width=0.8)
    c.label((1.7, 2.7), r"\text{pure water}", pos="right", size="footnotesize", color="ink")
    # the buffer: flat, then bends down where the reserve runs out
    c.function(lambda x: 2 + 5 / (1 + math.exp(2.2 * (x - 8))), 0, 10, n=160, color="accent", width=1.6)
    c.label((4.4, 7.9), r"\text{the buffer}", pos="right", size="footnotesize", color="accent")
    c.text((9.0, 3.3), "reserve spent", pos="center", size="scriptsize", color="mutedtext")
