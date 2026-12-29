"""F6, Chapter 14, fig:f6-14-page-and-memory (section 1). What stands on the page, and what the running Python holds."""

from _f6_14 import GLASS, box, cell, code, head, row, say, sheet, w
from bhb.figlib import figure

W, H = w(1), 2.95


@figure("f6-14-page-and-memory", size=(W, H), aspect="equal",
        alt="On the left a page with three cells, numbered 1, 2 and 3. On the right a frame with two names: with bag, a "
            "row of the three boxes 3900, 3950 and 3400, and bag, a box with 150. Arrows lead from cells 1 and 2 to the "
            "boxes, and an arrow leads back to the value 3600.0 under cell 3.")
def page_and_memory(c):
    c.view(0, W, 0, H)
    head(c, 1.38, 2.78, "the page")
    head(c, 4.14, 2.78, "the running Python")
    sheet(c, 0.03, 0.10, 2.70, 2.52)
    cell(c, 0.07, 2.36, 2.50, 1, ["with_bag = [3900,", "~~~~3950, 3400]"])
    cell(c, 0.07, 1.62, 2.50, 2, ["bag = 150"])
    cell(c, 0.07, 1.10, 2.50, 3, ["sum(with_bag)", "~~~~/ len(with_bag) - bag"], out="3600.0")
    c.rounded_rect(3.12, 0.10, W - 0.03, 2.62, 0.10, fill=GLASS, color="ink", width=1.1)
    code(c, 3.32, 2.36, "with_bag", pos="right")
    row(c, 3.32, 1.92, 0.50, 0.30, ["3900", "3950", "3400"], places=True)
    code(c, 3.32, 1.46, "bag", pos="right")
    box(c, 3.32, 1.02, 0.50, 0.30, "150")
    c.arrow((2.62, 2.14), (3.27, 2.07), width=1.2)
    c.arrow((2.62, 1.51), (3.27, 1.20), width=1.2)
    c.arrow((3.27, 0.56), (2.62, 0.56), width=1.2)
    say(c, 3.34, 0.56, "adds and divides", pos="right")
