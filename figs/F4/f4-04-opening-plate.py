"""F4, Chapter 4, fig:opening-plate. Three hundred cells from three mice, counted two ways. On the left each mouse

keeps its colour, so the hundred cells of one mouse read as one unit seen many times. On the right the colours are
thrown away and the cells are poured into one cloud, counted as three hundred units on their own.
"""

from _f4_04 import CODE, MOUSE, cells, mouse, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels side by side under the question are these 300 or 3. The left panel shows three mice, drawn as"
       " three simple outlines, each with a hundred small dots inside it for the hundred cells measured from that"
       " mouse. The dots of the first mouse are one shade, the dots of the second mouse another shade, and the dots"
       " of the third mouse a third shade, so each mouse and its cells share a colour. A bracket under the three"
       " mice is labelled three mice, three units. The right panel shows the same three hundred dots tipped out into"
       " one cloud, all drawn in a single colour so the mouse each dot came from is lost. A bracket under the cloud"
       " is labelled three hundred cells, counted as if three hundred units. A line between the panels warns that"
       " the second count treats cells from the same mouse as if they stood on their own.")

YS = [7.2, 4.6, 2.0]


@figure("f4-04-opening-plate", size=(w(1.0), 3.1), panels=2, cols=2, aspect="equal", alt=ALT)
def opening_plate(left, right):
    left.text((5.0, 9.4), "count by mouse", pos="center", size="footnotesize")
    for k, y in enumerate(YS):
        mouse(left, 2.4, y, s=0.9, color=MOUSE[k])
        cells(left, 6.2, y, n=16, spread=0.95, color=MOUSE[k], seed=k)
    left.segment((4.4, 1.0), (9.3, 1.0), color="ink", width=1.0)
    left.text((6.8, 0.5), "three mice, three units", pos="center", size="scriptsize")

    right.text((5.0, 9.4), "count by cell", pos="center", size="footnotesize")
    for k in range(3):
        cells(right, 5.0, 5.2, n=16, spread=2.6, color="mutedtext", seed=k + 4)
    right.spline([(2.1, 5.2), (2.4, 7.9), (5.0, 8.3), (7.6, 7.9), (7.9, 5.2),
                  (7.6, 2.5), (5.0, 2.1), (2.4, 2.5), (2.1, 5.2)],
                 color="muted", width=0.9, dash="dashed")
    right.segment((2.0, 1.0), (8.0, 1.0), color="ink", width=1.0)
    right.text((5.0, 0.5), "three hundred cells, as if units", pos="center", size="scriptsize")
    left.caption = "are these 300 or 3?"
    right.caption = "are these 300 or 3?"
