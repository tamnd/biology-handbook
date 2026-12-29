"""F11, Chapter 14, fig:new-powers-across-scales. Six levels, from a molecule to the world, and a question at each."""

import math

from _f11_14 import CODE, box, sheet, w  # noqa: F401
from _f11_table import empty_chair, person
from bhb.figlib import figure, tint

LEVELS = [("The molecule", "which hand does it have?"), ("The cell", "does it multiply?"),
          ("The body", "would its defences notice?"), ("The laboratory", "who asked before the start?"),
          ("The country", "is it advice or a duty?"), ("The world", "who is not here?")]
STEP, BASE = 0.52, 0.42


@figure("f11-14-new-powers-across-scales", size=(w(1), 3.45), aspect="equal",
        alt="A ladder of six levels from bottom to top, each with a small drawing, a name and a question. The molecule, "
            "two mirror shapes: which hand does it have? The cell, a round cell with a dashed outline: does it multiply? "
            "The body, a plain figure: would its defences notice? The laboratory, a form with an empty box: who asked "
            "before the start? The country, a page with a square: is it advice or a duty? The world, a ring of dots with "
            "one empty chair: who is not here? An arrow at the left goes up and reads: harder to call back. An arrow at "
            "the right goes down and reads: earlier to ask.")
def across(c):
    for k, (name, q) in enumerate(LEVELS):
        y = BASE + STEP * k
        if k:
            c.segment((0.5, y - STEP / 2), (4.8, y - STEP / 2), color="muted", width=0.5)
        c.text((1.42, y), rf"\textbf{{{name}}}", pos="right", size="footnotesize")
        c.text((2.62, y), q, pos="right", size="footnotesize")
    x = 0.98
    for s in (-1, 1):                                            # two mirror shapes
        c.path([(x + s * 0.05, BASE - 0.13), (x + s * 0.05, BASE + 0.13), (x + s * 0.24, BASE + 0.13), (x + s * 0.24, BASE + 0.04)],
               color="ink", width=1.6)
    c.segment((x, BASE - 0.19), (x, BASE + 0.19), color="muted", width=0.7, dash="dashed")
    y = BASE + STEP
    c.circle((x, y), 0.19, color="ink", width=1.0, fill="white", dash="dashed")
    c.circle((x + 0.03, y), 0.07, color="ink", width=0.8, fill=tint("ink", 0.8), dash="dashed")
    person(c, x, y + STEP - 0.24, 0.25, skin="b", hair="black", cut="short", seat="none", hands=True)
    y = BASE + 3 * STEP
    sheet(c, x, y, 0.32, 0.42, rows=5)
    box(c, x + 0.0, y - 0.18, x + 0.13, y - 0.1, fill="white", width=0.7)
    y += STEP
    sheet(c, x, y, 0.32, 0.42, rows=5)
    box(c, x - 0.05, y - 0.17, x + 0.05, y - 0.07, fill=tint("series5", 0.35), width=0.8)
    y += STEP
    for k in range(8):
        a = math.radians(-90 + 45 * k)
        px, py = x + 0.24 * math.cos(a), y + 0.18 * math.sin(a)
        if k:
            c.circle((px, py), 0.045, color="ink", width=0.7, fill=tint("series1", 0.35))
    empty_chair(c, x, y - 0.23, 0.15)
    top = BASE + 5 * STEP
    c.segment((0.3, BASE - 0.12), (0.3, top + 0.2), color="ink", width=1.2, arrow="->")
    c.segment((5.0, top + 0.2), (5.0, BASE - 0.12), color="ink", width=1.2, arrow="->")
    c.text((0.05, 0.02), "harder to call back", pos="right", size="footnotesize")
    c.text((5.24, 0.02), "earlier to ask", pos="left", size="footnotesize")
