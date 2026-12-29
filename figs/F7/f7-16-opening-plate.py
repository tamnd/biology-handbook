"""F7, Chapter 16, fig:f7-16-opening-plate. The graph of Chapter 1 with its legend, read backwards with a pencil."""

from _f7_16 import CODE, PALE, inch, lines, ring, say  # noqa: F401
from bhb.figlib import figure


@figure(
    "f7-16-opening-plate",
    size=(5.32, 3.5),
    alt=(
        "A poster. At the top a small graph with two dots and bars, at 1 for 25 degrees and at 3 for 37 degrees, "
        "titled protein X rises after warmth. Below it a legend of four lines. A reader's pencil has underlined the "
        "first line, the ratio set to 1, ringed n equals 3 on the second line, ringed the representative-blot line, "
        "and written three questions in the margin: what was measured, which control is here, which one is missing."
    ))
def opening_plate(c):
    inch(c)
    # the poster
    c.rounded_rect(-0.1, -1.55, 3.05, 1.75, 0.04, fill="white", color="muted", width=0.9)
    # the little graph
    gx, gy, gw, gh = 0.78, -0.15, 1.8, 1.35
    c.segment((gx, gy), (gx, gy + gh), color="ink", width=1.1)
    c.segment((gx, gy), (gx + gw, gy), color="ink", width=1.1)
    for v, lab in ((0, "0"), (gh * 0.5 / 1.5, "1"), (gh, "3")):
        c.segment((gx - 0.05, gy + v), (gx, gy + v), color="ink", width=1.0)
        say(c, gx - 0.12, gy + v, lab, pos="left")
    for u, m, s, lab in ((0.55, 1.0, 0.20, "25 °C"), (1.4, 3.0, 0.36, "37 °C")):
        px = gx + u
        py = gy + gh * m / 3.0
        c.segment((px, gy + gh * (m - s) / 3.0), (px, gy + gh * (m + s) / 3.0), color="series1", width=1.4)
        c.point((px, py), color="series1", r=2.8)
        say(c, px, gy - 0.14, lab)
    say(c, gx + gw / 2 - 0.25, gy + gh + 0.3, r"\textbf{protein X rises after warmth}")
    say(c, gx - 0.42, gy + gh / 2, "X / Pgk1", pos="above", gap=0)
    # the legend, line by line
    leg = [
        "Figure. X divided by Pgk1, mean at 25 °C set to 1.",
        "n = 3 cultures give each mean.",
        "Bars are standard deviations.",
        "A representative blot is shown.",
    ]
    for i, line in enumerate(leg):
        say(c, 0.08, -0.62 - 0.26 * i, line, pos="right", gap=0)
    # pencil marks, anchored to the start of a line so they hold in both languages
    c.segment((0.05, -0.73), (2.9, -0.73), color="series2", width=1.3)  # underline the first line
    ring(c, 0.23, -0.88, 0.22, 0.13)          # ring 'n = 3' at the start of line two
    ring(c, 0.92, -1.40, 1.00, 0.15)          # ring the whole representative-blot line
    # the margin questions
    qs = ["What was measured?", "Which control is here?", "Which one is missing?"]
    for i, q in enumerate(qs):
        c.text((3.3, 1.2 - 1.15 * i), r"\strut " + q, pos="right", size="small,align=left", box=(2.0, 0.6))
        c.text((3.2, 1.2 - 1.15 * i), r"\textbf{?}", color="series2")
    say(c, 1.48, 1.95, "read it backwards, one line at a time")
