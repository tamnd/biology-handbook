"""F7, Chapter 15, fig:f7-15-opening-plate. Half of the cells are bright, half are dark, and the mean lies between them."""

from _f7_15 import CELL, CODE, GLASS, GLOW, axes, card, flask, head, hill, inch, lines, say, scattered  # noqa: F401
from bhb.figlib import figure, tint

LOW, HIGH = 10, 1000
MEAN = (LOW + HIGH) / 2
assert MEAN == 505


@figure(
    "f7-15-opening-plate",
    size=(5.33, 3.1),
    alt=(
        "On the left a flask with twelve yeast cells, six green and six pale. An arrow leads to a meter that shows 505. On the "
        "right a chart of the light of each cell on a scale from 1 to 10,000. It has two peaks, one at 10 and one at 1,000. A "
        "dashed line at 505 stands where no cell is."
    ))
def plate(c):
    inch(c)
    at = [(u, v + 0.12) for u, v in scattered(12, 0.52, 0.62, 0.2, 5, taper=0.42)]
    flask(c, 0.75, 1.45, 1.55, at=at, fills=(GLOW, CELL), r=0.078, level=0.52)
    c.arrow((0.75, 1.36), (0.75, 1.02), color="muted", width=1.4)
    c.rounded_rect(0.16, 0.42, 1.34, 0.98, 0.07, fill=tint("muted", 0.88), color=GLASS, width=1.1)
    c.rounded_rect(0.32, 0.54, 1.18, 0.86, 0.03, fill="white", color=GLASS, width=0.8)
    c.text((0.75, 0.7), r"\textbf{505}", size="normalsize")
    say(c, 0.75, 0.22, "light per cell, all together")
    a = axes(c, 2.3, 0.55, 2.85, 1.85, (1, 10000), (0, 1.15), xt=(1, 10, 100, 1000, 10000), xlog=True)
    for mid, fill in ((LOW, CELL), (HIGH, GLOW)):
        c.path(hill(a, mid, 0.085, 1.0, mid / 2.2, mid * 2.2), closed=True, fill=fill, color="ink", width=1.0)
    c.segment(a(MEAN, 0), a(MEAN, 1.24), color="accent", width=1.3, dash="dashed")
    p = a(MEAN, 1.24)
    lines(c, (p[0] - 0.05, p[1] + 0.03), "the mean, 505", pos="above", gap=1, color="accent")
    say(c, a(10, 0)[0], a(0, 1.0)[1] + 0.12, "dark cells")
    say(c, a(2600, 0)[0] + 0.05, a(0, 1.0)[1] - 0.1, "green cells")
    say(c, 3.72, 0.22, "light of one cell (units)")
    c.text((2.14, 1.45), r"\rotatebox{90}{\strut number of cells}", box=(0.45, 2.4))
