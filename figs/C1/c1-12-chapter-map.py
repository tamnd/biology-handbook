"""C1, Chapter 12, fig:chapter-map. The path through the chapter, drawn at one cell: the signal molecule outside, the
receptor in the skin, the relay inside with a branch for cyclic AMP and one for calcium, and the response. A loop
below, the switch-off, returns from the response to the start. Section 5 stands beside a row of other cells and section
6 beside a wrong idea, crossed out. A map, not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import tint
from _c1_12 import CELL, MESSENGER, RECEPTOR, RESPONSE, SIGNAL, SKIN, box


CODE = "C1"


@figure("c1-12-chapter-map", size=(4.77, 2.9),
        alt="A path with four stops in a row, with a small heart cell drawn around them. First stop, the signal"
            " molecule outside the cell. Second stop, the receptor in the skin. Third stop, the relay inside the"
            " cell, with a branch for cyclic AMP and one for calcium. Fourth stop, the response. A loop below the"
            " path, marked switch off, returns from the response to the start. Section numbers 1 to 4 stand at the"
            " stops, 5 beside a row of other cells, 6 beside the wrong ideas, marked with a cross.")
def chapter_map(c):
    inches(c, 4.77, 2.9)
    # One heart cell: the signal stands outside, the receptor in the skin, the rest inside.
    c.rounded_rect(1.72, 1.0, 4.6, 2.62, 0.16, fill=CELL, color=SKIN, width=1.6)
    y = 2.1
    c.rounded_rect(0.03, y - 0.24, 0.95, y + 0.24, 0.07, color=SIGNAL, width=1.2)
    lines(c, (0.49, y), r"signal\\molecule", color=SIGNAL)
    for x, wide, words, col in ((1.72, 0.8, "receptor", RECEPTOR), (2.86, 0.72, "relay", "ink"), (3.99, 0.86, "response", RESPONSE)):
        c.rounded_rect(x - wide / 2, y - 0.24, x + wide / 2, y + 0.24, 0.07, fill="white", color=col, width=1.2)
        lines(c, (x, y), words, color=col)
    for x, n in ((0.03, 1), (1.32, 2), (2.5, 3), (3.56, 4)):
        c.text((x + 0.02, y + 0.24), str(n), pos="above right", color="accent", gap=1.5)
    for a, b in ((0.95, 1.32), (2.12, 2.5), (3.22, 3.56)):
        c.arrow((a + 0.02, y), (b - 0.02, y), color="ink")
    for x, words in ((2.45, "cyclic AMP"), (3.3, "calcium")):
        c.arrow((2.86 + (0.1 if x > 2.86 else -0.1), y - 0.26), (x + (0.0 if x > 2.86 else 0.05), 1.58), color=MESSENGER)
        c.text((x, 1.56), words, pos="below", color=MESSENGER, gap=1)
    c.path([(3.99, y - 0.26), (3.99, 0.8), (0.49, 0.8), (0.49, y - 0.27)], color="muted", dash="dashed", arrow="->")
    c.text((1.1, 0.8), "switch off", pos="above", color="muted", gap=2)
    for k in range(3):
        p = (0.28 + 0.4 * k, 0.33)
        c.polygon(shape.place(shape.blob(0.17, 0.14, rough=0.06, rs=shape.rng(f"other{k}")), p), fill=CELL, color=SKIN, width=1.1)
        c.circle(p, 0.045, fill=tint("dna", 0.6), color="dna", width=0.6)
    c.text((0.02, 0.48), "5", pos="above right", color="accent", gap=0.5)
    c.text((1.32, 0.33), "other cells", pos="right", gap=0)
    c.rounded_rect(3.06, 0.16, 4.6, 0.5, 0.07, color="ink", width=0.9)
    for s in (-1, 1):
        c.segment((3.18, 0.33 - 0.07 * s), (3.32, 0.33 + 0.07 * s), color="accent", width=1.8)
    c.text((3.4, 0.33), "wrong ideas", pos="right", gap=0)
    c.text((3.08, 0.5), "6", pos="above right", color="accent", gap=1)
