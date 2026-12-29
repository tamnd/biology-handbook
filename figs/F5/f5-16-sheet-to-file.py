"""F5, Chapter 16, fig:f5-16-sheet-to-file (05-a-model-that-a-machine-can-read.md). Each line of a model file has its place
on the sheet that was written by hand."""

import re

from _f5_16 import CODE, box, flow, lines, push, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.1
ROWS = (2.42, 1.93, 1.44, 0.72)
CODES = (('<parameter id="h" value="8.92"', '  units="cm" constant="false"/>'),
         ('<parameter id="H" value="254.5"', '  units="cm" constant="true"/>'),
         ('<parameter id="r" value="0.0969"', '  units="per_day" constant="true"/>'),
         ('<rateRule variable="h">', '  r * h * (1 - h / H)', '</rateRule>'))


def typed(words):
    """Words of a file in the type of a file, with every space kept. A number of a file has a point in every language."""
    return "\\texttt{" + re.sub(r"(?<=\d)\.(?=\d)", "{.}", words).replace("_", "\\_").replace('"', "\\char34 ").replace(" ", "~").replace("\\char34~", "\\char34 ") + "}"


@figure("f5-16-sheet-to-file", size=(W, H), aspect="equal",
        alt="Left, a sheet by hand: the start, 8.92 centimetres, the parameters H and r with values and units, and below"
            " them a rounded box named h with a solid arrow into it named growth, and two dashed arrows from the box to"
            " the arrow, one with a plus sign and one with a minus sign. Right, a file with four parts, one for h, one for"
            " H, one for r and one for the rate of h. Thin lines join each part of the sheet to its part of the file.")
def sheet_to_file(c):
    c.view(0, W, 0, H)
    c.text((0.95, 2.96), "the sheet")
    c.text((3.8, 2.96), "the file")
    c.polygon([(0.05, 0.12), (1.85, 0.12), (1.85, 2.78), (0.05, 2.78)], color="ink", width=0.8, fill="white")
    c.polygon([(2.3, 0.12), (5.27, 0.12), (5.27, 2.78), (2.3, 2.78)], color="ink", width=0.8, fill=tint("ink", 0.95))
    for y, words in zip(ROWS, ("start: $h = 8.92$ cm", "$H = 254.5$ cm", "$r = 0.0969$ per day"), strict=False):
        c.text((0.17, y), words, pos="right")
    box(c, 1.45, 0.62, "$h$")
    flow(c, (0.35, 0.62), (1.21, 0.62))
    c.text((0.55, 0.42), "growth")
    push(c, (1.36, 0.81), (1.1, 1.08), (0.72, 0.68), sign="+", at=(1.12, 1.07))
    push(c, (1.36, 0.43), (1.13, 0.24), (0.88, 0.56), sign="-", at=(1.13, 0.25))
    for y, code in zip(ROWS, CODES, strict=True):
        top = y + 0.08 * (len(code) - 1)
        for k, words in enumerate(code):
            c.text((2.4, top - 0.16 * k), typed(words), pos="right")
        c.segment((1.85, y), (2.3, y), color="accent", width=0.9)
