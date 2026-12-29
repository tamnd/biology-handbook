"""F6, Chapter 14, fig:f6-14-summary (summary.md). From the page of a stranger to a number that you may use."""

from _f6_14 import GLASS, HOLE, box, code, penguin, row, say, sheet, tick, w
from bhb.figlib import figure

W, H = w(1), 2.02


@figure("f6-14-summary", size=(W, H), aspect="equal",
        alt="Five drawings in a row with arrows: a page with cells 1, 3 and 4, a lens over lines of program, a page "
            "with cells 1, 2 and 3, a small row of boxes with a tick, and a penguin with the "
            "value 3600.0 g.")
def summary(c):
    c.view(0, W, 0, H)
    base = 0.42
    x = [0.08, 1.20, 2.36, 3.42, 4.52]
    for a, n in ((x[0], (1, 3, 4)), (x[2], (1, 2, 3))):
        sheet(c, a, base, 0.80, 1.06)
        for i, k in enumerate(n):
            y = base + 0.80 - 0.26 * i
            code(c, a + 0.20, y - 0.08, f"[{k}]")
            c.polygon([(a + 0.35, y - 0.17), (a + 0.70, y - 0.17), (a + 0.70, y + 0.01), (a + 0.35, y + 0.01)], fill="white" if i < 2 else HOLE, color="ink", width=0.7)
    # read: a lens over a line
    for i, long in enumerate((0.56, 0.42, 0.60, 0.36)):
        c.segment((x[1], base + 0.86 - 0.20 * i), (x[1] + long, base + 0.86 - 0.20 * i), color="muted", width=1.5)
    c.segment((x[1] + 0.56, base + 0.36), (x[1] + 0.74, base + 0.12), color="ink", width=3.4)
    c.circle((x[1] + 0.42, base + 0.56), 0.24, n=50, fill=GLASS, color="ink", width=1.6)
    c.segment((x[1] + 0.26, base + 0.56), (x[1] + 0.58, base + 0.56), color="ink", width=2.2)
    # test: a case done by hand
    row(c, x[3] + 0.02, base + 0.60, 0.25, 0.25, ["", "", ""], fills=[GLASS] * 3)
    c.arrow((x[3] + 0.395, base + 0.55), (x[3] + 0.395, base + 0.32), width=1.1)
    box(c, x[3] + 0.27, base + 0.02, 0.25, 0.25, "", fill=HOLE)
    tick(c, x[3] + 0.68, base + 0.12, 0.22)
    # the bird and its number
    penguin(c, "Adelie", x[4] + 0.38, base, 1.10, k=0.9)
    code(c, x[4] + 0.38, base - 0.18, "3600.0 g")
    for a, b in ((0.90, 1.12), (2.04, 2.28), (3.22, 3.38), (4.32, 4.56)):
        c.arrow((a, base + 0.52), (b, base + 0.52), width=1.4)
    for a, words in ((x[0] + 0.40, "the page"), (x[1] + 0.38, "read"), (x[2] + 0.40, "run all"), (x[3] + 0.42, "test"), (x[4] + 0.38, "use")):
        say(c, a, base + 1.36, r"\textbf{" + words + "}")
    for a, words in ((x[1] + 0.38, "each line"), (x[2] + 0.40, "from a restart"), (x[3] + 0.42, "a case by hand")):
        say(c, a, base - 0.18, words)
