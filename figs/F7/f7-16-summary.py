"""F7, Chapter 16, fig:f7-16-summary. Reading a figure backwards: four questions, and the three things you name."""

from _f7_16 import CODE, PALE, WARN, head, inch, say  # noqa: F401
from bhb.figlib import BACK, figure

STEPS = [
    ("What was measured?", "X divided by Pgk1, mean at 25 °C set to 1."),
    ("What must be true?", "The same amount was loaded in each lane."),
    ("How could it go wrong?", "One lane overloaded, or the band chosen by hand."),
    ("What would I ask to see?", "The loading control, and the uncut lanes."),
]
NAMES = [
    ("what was measured", "the ratio X / Pgk1", "series1"),
    ("the control that is there", "Pgk1, the loading control", "muted"),
    ("the control that is missing", "a repeat with a fresh culture", "series2"),
]


@figure(
    "f7-16-summary",
    size=(5.3, 3.3),
    alt=(
        "On the left, four questions to ask of any figure, one under the other, each with a short answer for the "
        "running case. On the right, three boxes name what a careful reader states: what was measured, the control "
        "that is there, and the control that is missing."
    ))
def summary(c):
    inch(c)
    head(c, 1.45, 3.1, "Ask, in order:")
    for i, (q, a) in enumerate(STEPS):
        y = 2.65 - i * 0.66
        c.text((0.1, y + 0.12), r"\textbf{" + q + "}", pos="right", size="footnotesize,align=left", box=(2.7, 0.3))
        c.text((0.25, y - 0.14), a, pos="right", size="footnotesize,align=left", box=(2.55, 0.3))
    head(c, 4.2, 3.1, "Then name:")
    for i, (hd, body, col) in enumerate(NAMES):
        y = 2.5 - i * 0.85
        c.rounded_rect(3.1, y - 0.3, 5.2, y + 0.3, 0.06, fill=PALE, color=col, width=1.0, layer=BACK)
        c.text((3.22, y + 0.1), r"\textbf{" + hd + "}", pos="right", size="footnotesize,align=left", box=(1.95, 0.25))
        c.text((3.22, y - 0.14), body, pos="right", size="footnotesize,align=left", box=(1.95, 0.25))
