"""F1, Chapter 16, fig:opening-plate. Two cards side by side: a number with a home, carrying its method, organism,

condition and range and naming its source, against a bare number that has lost all of these. The chapter is about
the difference between the two.
"""

from _f1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def card(c, x0, x1, y0, y1, fill):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=1.1, fill=fill)


@figure("f1-16-opening-plate", size=(w(1), 3.3), aspect="auto",
        alt="Two cards side by side. The left card, headed a number with a home, carries one figure, about 38"
            " trillion bacteria, and four lines below it: method, a volume times a density; organism, a"
            " reference man of 70 kilograms; condition, the large intestine; range, about a factor of two. A"
            " source line at the foot reads Sender, Fuchs and Milo, 2016. The right card, headed a number with"
            " no home, carries one figure, ten to one, floating alone, with the four lines blank and the source"
            " line marked with a question mark.")
def opening_plate(c):
    gap = 0.5
    y0, y1 = 0.5, 8.2
    xl0, xl1 = 0.3, 4.3
    xr0, xr1 = xl1 + gap, xl1 + gap + 4.0

    # Left card: a number with a home.
    card(c, xl0, xl1, y0, y1, tint("ink", 0.96))
    cxl = (xl0 + xl1) / 2
    c.text((cxl, y1 - 0.5), "a number with a home", pos="center", size="footnotesize")
    c.text((cxl, y1 - 1.3), "about 38 trillion", pos="center", size="normalsize")
    c.text((cxl, y1 - 1.85), "bacteria", pos="center", size="footnotesize", color="mutedtext")
    rows = [("method", "a volume times a density"), ("organism", "a reference man, 70 kg"),
            ("condition", "the large intestine"), ("range", "about a factor of two")]
    y = y1 - 2.7
    for name, val in rows:
        c.text((xl0 + 0.3, y), name, pos="right", size="footnotesize")
        c.text((xl0 + 0.3, y - 0.4), val, pos="right", size="footnotesize", color="mutedtext")
        y -= 1.0
    c.segment((xl0 + 0.2, y0 + 0.7), (xl1 - 0.2, y0 + 0.7), color="muted", width=0.7)
    c.text((cxl, y0 + 0.35), "source: Sender, Fuchs, Milo, 2016", pos="center", size="footnotesize",
           color="mutedtext")

    # Right card: a number with no home.
    card(c, xr0, xr1, y0, y1, "white")
    cxr = (xr0 + xr1) / 2
    c.text((cxr, y1 - 0.5), "a number with no home", pos="center", size="footnotesize")
    c.text((cxr, y1 - 1.3), "ten to one", pos="center", size="normalsize")
    c.text((cxr, y1 - 1.85), "(of what, measured how?)", pos="center", size="footnotesize", color="mutedtext")
    y = y1 - 2.7
    for name in ("method", "organism", "condition", "range"):
        c.text((xr0 + 0.3, y), name, pos="right", size="footnotesize")
        c.segment((xr0 + 1.7, y - 0.05), (xr1 - 0.3, y - 0.05), color="muted", width=0.7, dash="dashed")
        y -= 1.0
    c.segment((xr0 + 0.2, y0 + 0.7), (xr1 - 0.2, y0 + 0.7), color="muted", width=0.7)
    c.text((cxr, y0 + 0.35), "source: ?", pos="center", size="footnotesize", color="mutedtext")
