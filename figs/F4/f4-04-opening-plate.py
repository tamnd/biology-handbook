"""F4, Chapter 4, fig:opening-plate. Three hundred cells from three mice, counted two ways. On the left each mouse

keeps its colour, so the hundred cells of one mouse read as one unit seen many times. On the right the colours are
thrown away and the cells are poured into one cloud, counted as three hundred units on their own.
"""

from _f4_04 import MOUSE, cells, mouse, w
from bhb.figlib import figure

ALT = ("Two halves side by side under the question are these 300 or 3. The left half is headed count by mouse and"
       " shows three mice in outline, each with a cloud of a hundred small dots beside it for the hundred cells"
       " measured from that mouse. The first mouse and its dots have one colour, the second mouse and its dots"
       " another, and the third mouse and its dots a third. A bracket under the three rows is labelled three mice,"
       " three units. The right half is headed count by cell and shows the same three hundred dots tipped out into"
       " one cloud with a dashed edge, all drawn in one grey, so the mouse each dot came from is lost. A bracket"
       " under the cloud is labelled three hundred cells, as if units. A dashed line stands between the two halves.")


@figure("f4-04-opening-plate", size=(w(1.0), 3.3), aspect="equal", alt=ALT)
def opening_plate(c):
    c.text((5.3, 6.45), "are these 300 or 3?")
    c.segment((5.3, 0.1), (5.3, 6.05), color="muted", width=0.8, dash="dashed")

    c.text((2.35, 5.85), "\\strut count by mouse")
    for k, y in enumerate((4.85, 3.25, 1.65)):
        mouse(c, 1.35, y, s=0.55, color=MOUSE[k])
        cells(c, 3.55, y, n=100, spread=0.7, color=MOUSE[k], seed=k, r=1.0)
    c.brace((4.45, 0.75), (0.25, 0.75), "three mice, three units", math=False)

    c.text((8.15, 5.85), "\\strut count by cell")
    cells(c, 8.15, 3.25, n=300, spread=2.05, color="mutedtext", seed=4, r=1.0)
    c.circle((8.15, 3.25), 2.3, color="muted", width=0.9, dash="dashed")
    c.brace((10.45, 0.75), (5.85, 0.75), "three hundred cells, as if units", math=False)
