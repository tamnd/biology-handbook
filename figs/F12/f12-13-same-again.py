"""F12, Chapter 13, fig:f12-13-same-again (section 5). The same cold twice, a different cold, and new men. Counts of the Commission on Acute Respiratory Diseases 1947."""

from _f12_13 import closed, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.30
ROWS = [("the first cold", 5, 6), ("the same cold, three weeks later", 0, 6), ("a different cold", 3, 6), ("new men, the first cold", 2, 5)]


def man(c, x, y, ill):
    """A small figure with its middle bottom at (x, y), 0.4 tall."""
    q = put(x, y, 1.0)
    fill, edge = ("accent", "accent") if ill else ("white", "ink")
    c.polygon(q(closed((-0.085, 0.0), (-0.09, 0.15), (-0.06, 0.225), (0.0, 0.24), (0.06, 0.225), (0.09, 0.15), (0.085, 0.0))), fill=fill, color=edge, width=0.9)
    c.circle((x, y + 0.315), 0.068, fill=fill, color=edge, width=0.9)


@figure("f12-13-same-again", size=(W, H), aspect="equal",
        alt="Four rows of small figures of men; the ill ones are filled in red. The first cold: 5 of 6 are ill. The same cold again after three weeks: 0 of 6. A different cold: 3 of 6. "
            "New men with the first cold: 2 of 5.")
def rows(c):
    c.view(0, W, 0, H)
    for i, (name, ill, n) in enumerate(ROWS):
        y = H - 0.48 - 0.57 * i
        if i:
            c.segment((0.02, y + 0.475), (W - 0.04, y + 0.475), color="light", width=0.8)
        say(c, 0.02, y + 0.18, name, pos="right")
        for k in range(n):
            man(c, 2.62 + 0.30 * k, y, k < ill)
        say(c, W - 0.04, y + 0.18, rf"\textbf{{{ill} of {n}}}", pos="left")
