"""F11, Chapter 5, fig:summary. One genome, and the four who may ask to read it."""

from _f11_05 import CODE, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint

ASK = [(0, 1, "anybody with a list", "can find the name", ("fewer facts, a door",)),
       (1, 1, "the family", "learns about itself", ("ask, weigh,", "offer a letter")),
       (0, 0, "the insurer", "asks for the price of a risk", ("a law with a date",)),
       (1, 0, "the police", "ask for a name", ("a law, a court,", "a short list of crimes"))]


@figure("f11-05-summary", size=(w(1), 3.2), aspect="equal",
        alt="A circle in the middle reads: one genome. Four lines lead to four boxes, each with a wish and "
            "what helps. Anybody with a list: can find the name; fewer facts, a door. The family: learns "
            "about itself; ask, weigh, offer a letter. The insurer: asks for the price of a risk; a law with "
            "a date. The police: ask for a name; a law, a court, a short list of crimes. A line below reads: "
            "about 30 markers name a person, and half of them are your mother's.")
def summary(c):
    cx, cy = 2.645, 1.82
    for right, up, *_ in ASK:
        c.segment((cx, cy), (3.3 if right else 1.99, 2.35 if up else 1.29), color="ink", width=1.4)
    c.circle((cx, cy), 0.46, color="ink", width=1.6, fill=tint("series1", 0.6))
    mid(c, cx, cy, ("one", "genome"))
    for right, up, name, wish, help_ in ASK:
        x0, y0 = (3.3 if right else 0.01), (1.88 if up else 0.54)
        x1, y1 = x0 + 1.98, y0 + 1.2
        box(c, x0, y0, x1, y1, fill="white", width=1.0)
        box(c, x0, y1 - 0.3, x1, y1, fill=tint("series1", 0.75), width=1.0)
        box(c, x0, y0, x1, y0 + 0.48, fill=tint("series5", 0.82), width=1.0)
        m = (x0 + x1) / 2
        mid(c, m, y1 - 0.15, name)
        mid(c, m, y0 + 0.69, wish)
        mid(c, m, y0 + 0.24, help_)
    mid(c, cx, 0.2, ("about 30 markers name a person,", "and half of them are your mother's"))
