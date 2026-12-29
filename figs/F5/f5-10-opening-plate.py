"""F5, Chapter 10, fig:f5-10-opening-plate (index.md). One small figure for each of the 763 boys of the school: 512 who had
been ill and 251 who were not."""

from _f5_10 import CODE, ILL, SUS, figurine, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
ROWS = 16
PITCH, STEP, TALL = 0.1015, 0.196, 0.172


def crowd(c, x0, count, fill, edge):
    """`count` figures in columns of ROWS, from the left; the last column is not full."""
    shapes = []
    for k in range(count):
        col, row = divmod(k, ROWS)
        x = x0 + PITCH * (col + 0.5) + (0.012 if row % 2 else -0.012)
        shapes += figurine(x, 0.08 + STEP * (ROWS - 1 - row), TALL)
        if len(shapes) >= 2 * ROWS or k == count - 1:          # one path for each column
            c.shapes(shapes, color=edge, width=0.6, fill=fill)
            shapes = []


@figure("f5-10-opening-plate", size=(W, H), aspect="equal",
        alt="A crowd of 763 small figures in rows, one for each boy of a boarding school. A block of 512 figures on the"
            " left is filled and named had been ill. A block of 251 figures on the right is drawn in outline and named"
            " never ill.")
def opening_plate(c):
    c.view(0, W, 0, H)
    left, right = 0.03, 3.6
    crowd(c, left, 512, ILL, None)
    crowd(c, right, 251, None, SUS)
    c.text((left + 16 * PITCH, 3.4), "\\strut 512 had been ill", color=ILL)
    c.text((right + 8 * PITCH, 3.4), "\\strut 251 never ill", color=SUS)
