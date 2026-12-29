"""F5, Chapter 10, fig:f5-10-three-boxes (01-three-boxes-of-people.md). The boxes and arrows of the model, and the table
where only eight of ten can still catch the disease."""

from _f5_10 import CODE, ILL, OVER, SUS, box, flow, head, lines, ring, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 1.95


@figure("f5-10-three-boxes", size=(W, H), aspect="equal",
        alt="Panel a: three rounded boxes in a row, S can still catch it, I has it, R is over it. A solid arrow from S to"
            " I is named beta S I over N and a solid arrow from I to R is named gamma I. A dashed arrow with a plus sign"
            " runs from box I back to the first arrow. Panel b: an ill person at a table with ten others. Eight are open,"
            " two are crossed. Of the ten, only the eight can catch the disease.")
def three_boxes(c):
    c.view(0, W, 0, H)
    c.text((0.02, 1.83), "\\strut (a)~the boxes and the arrows", pos="right")
    y, xs = 0.98, (0.36, 1.46, 2.46)
    for x, name, colour, words in zip(xs, ("$S$", "$I$", "$R$"), (SUS, ILL, OVER), (["can still", "catch it"], ["has it"], ["is over it"]), strict=True):
        box(c, x, y, name, colour)
        lines(c, x, y - 0.32, words)
    flow(c, (0.62, y), (1.2, y), width=1.4)
    flow(c, (1.72, y), (2.2, y), width=1.4)
    c.text((0.91, y - 0.2), "$\\beta S I/N$")
    c.text((1.96, y - 0.15), "$\\gamma I$")
    c.spline([(1.46, y + 0.2), (1.36, y + 0.47), (1.08, y + 0.47), (0.93, y + 0.06)], color="ink", width=0.9, dash="dashed", arrow="->")
    ring(c, 1.21, y + 0.52)
    x0, x1, r = 3.42, 5.02, 0.135
    c.text((3.0, 1.83), "\\strut (b)~one ill person at a table", pos="right")
    c.rounded_rect(x0, y - 0.26, x1, y + 0.26, 0.08, color="ink", width=0.9, fill=tint("ink", 0.92))
    states = ("SSRSS", "SSSRS")
    for row, up in zip(states, (1, -1), strict=True):
        for k, s in enumerate(row):
            head(c, x0 + 0.16 + 0.32 * k, y + up * 0.45, r, s)
    head(c, x0 - 0.2, y, r, "I")
    lines(c, (x0 + x1) / 2, y - 0.8, ["$S/N = 8/10$"])
