"""F1, Chapter 16, fig:number-card. The four parts of a measured number drawn as a card: the figure at the top,

then the method, the organism, the condition and the range, with the source that holds all four. This is the shape
in which the handbook keeps a number.
"""

from _f1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    ("method", "a volume times a density"),
    ("organism", "a reference man of 70 kg"),
    ("condition", "the large intestine"),
    ("range", "about a factor of two"),
]


@figure("f1-16-number-card", size=(w(0.85), 2.8), aspect="auto",
        alt="A single card headed one number, with a large figure near the top reading about 38 trillion"
            " bacteria. Below it four labelled rows, each with a small marker. Method, a volume times a density."
            " Organism, a reference man of 70 kilograms. Condition, the large intestine. Range, about a factor of"
            " two. A source line at the foot names a 2016 paper. A measured number carries its method, its"
            " organism, its condition and its range, and the source that holds all four.")
def number_card(c):
    x0, x1 = 0.6, 7.4
    y0, y1 = 0.4, 8.6
    c.rounded_rect(x0, y0, x1, y1, 0.18, color="ink", width=1.2, fill=tint("ink", 0.97))
    cx = (x0 + x1) / 2

    c.text((cx, y1 - 0.5), "one number", pos="center", size="footnotesize", color="mutedtext")
    c.text((cx, y1 - 1.35), "about 38 trillion bacteria", pos="center", size="normalsize")
    c.segment((x0 + 0.4, y1 - 2.0), (x1 - 0.4, y1 - 2.0), color="muted", width=0.7)

    y = y1 - 2.75
    for name, val in ROWS:
        c.point((x0 + 0.65, y), color="ink", r=1.8)
        c.text((x0 + 1.0, y), name, pos="right", size="footnotesize")
        c.text((cx + 0.3, y), val, pos="right", size="footnotesize", color="mutedtext")
        y -= 1.2

    c.segment((x0 + 0.4, y0 + 0.75), (x1 - 0.4, y0 + 0.75), color="muted", width=0.7)
    c.text((cx, y0 + 0.4), "source: Sender, Fuchs and Milo, 2016", pos="center", size="footnotesize",
           color="mutedtext")
