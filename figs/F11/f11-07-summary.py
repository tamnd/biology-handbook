"""F11, Chapter 7, fig:summary. The four lines of the chapter: what facts say and what people decide."""

from _f11_07 import CODE, box, gift, lamp_and_chair, post, ring, tint, w, words  # noqa: F401
from bhb.figlib import figure


def days(c, x, y):
    c.segment((x - 0.26, y - 0.12), (x + 0.26, y - 0.12), color="ink", width=1.2)
    for k in range(7):
        c.segment((x - 0.24 + 0.08 * k, y - 0.12), (x - 0.24 + 0.08 * k, y - 0.17), color="ink", width=0.8)
    post(c, x + 0.08, y - 0.12, y + 0.18)


ROWS = [
    (days, ("day fourteen",), ("a streak appears",), ("to stop here",)),
    (lambda c, x, y: ring(c, x, y - 0.02, 0.15), ("brain death",), ("the brain has stopped", "for good"), ("to call it death",)),
    (lambda c, x, y: gift(c, x, y - 0.01, 0.68), ("an organ",), ("who fits,", "and who waits"), ("who comes first",)),
    (lambda c, x, y: lamp_and_chair(c, x, y - 0.18, 0.8), ("the end of cure",), ("a treatment", "no longer helps"), ("to go on caring",)),
]
X = (0.7, 2.05, 3.75)
STEP = 0.52


@figure("f11-07-summary", size=(w(1), 2.45), aspect="equal",
        alt="A table of four rows with the columns: the line, what facts say, what people decide. Day fourteen: a streak "
            "appears; to stop here. Brain death: the brain has stopped for good; to call it death. An organ: who fits, "
            "and who waits; who comes first. The end of cure: a treatment no longer helps; to go on caring.")
def summary(c):
    top = 4 * STEP
    box(c, 0.02, top, 5.27, top + 0.32, fill=tint("ink", 0.9))
    for x, head in zip(X, ("the line", "what facts say", "what people decide")):
        words(c, x, top + 0.16, head)
    for k, (icon, *cells) in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0.02, y - STEP / 2, 5.27, y + STEP / 2, color="muted", width=0.7)
        icon(c, 0.34, y)
        for x, lines in zip(X, cells):
            words(c, x, y + 0.083 * (len(lines) - 1), lines)
