"""C1, Chapter 2, fig:microvilli-photo. Our own drawing in the style of an electron micrograph: the brush of fine
fingers on the top of gut cells. We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

CELL = tint("muted", 0.55)
BRUSH = tint("muted", 0.3)


def cell(c, x0, x1, top):
    """One gut cell: a body with a dense, even brush of fine fingers along its upper edge."""
    c.polygon([(x0, top - 20), (x1, top - 20), (x1, top), (x0, top)], color="ink", width=0.6, fill=CELL)
    rng = np.random.default_rng(abs(int(x0)) + 7)
    xs = np.arange(x0 + 0.5, x1, 0.7)
    for x in xs:
        h = 8 + rng.uniform(-0.6, 0.6)
        c.path([(x, top), (x + rng.uniform(-0.1, 0.1), top + h)], color=BRUSH, width=0.8)


@figure("c1-02-microvilli-photo", size=(HALF, 2.4), aspect="equal",
        alt="A drawing in the style of an electron micrograph of the top of cells from the intestine. A dense,"
            " even brush of fine parallel fingers covers the upper edge of each cell.")
def microvilli_photo(c):
    cell(c, -24, -1, 2)
    cell(c, 1, 24, 2)
    bio.not_to_scale(c, (0, -22))
