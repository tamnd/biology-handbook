"""F9, Chapter 14, fig:f9-14-four-silences. Four moments at which a silence is made, for John Edmonstone."""

from _f9_14 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

STEPS = [("made", ["the price, not", "his own words"], 1), ("kept", ["the museum's books,", "no paper of his"], 2),
         ("told", ["1978: two", "entries printed"], 4), ("remembered", ["Darwin's teacher", "and no more"], 6)]
LINES = 8


@figure("f9-14-four-silences", size=(w(1), 2.66), aspect="equal",
        alt="A strip of four steps from left to right. In each step a page has grey lines and an empty gap in "
            "colour. The gap grows. Made: the price, not his own words. Kept: the museum's books, no paper of "
            "his. Told: in 1978 two entries are printed. Remembered: Darwin's teacher and no more.")
def four_silences(c):
    c.view(0, 15.87, 0.75, 8.7)
    for k, (name, note, gap) in enumerate(STEPS):
        x = 2.05 + 3.92 * k
        words(c, x, 8.3, [name], color="ink", size="small")
        rect(c, x - 1.35, 2.75, x + 1.35, 7.75)
        step = 5.0 / (LINES + 1)
        first = (LINES - gap) // 2
        top, low = 7.75 - step * (first + 0.5), 7.75 - step * (first + gap + 0.5)
        rect(c, x - 1.35, low, x + 1.35, top, fill=tint("accent", 0.72), color="accent", width=0.9)
        for j in range(LINES):
            if not first <= j < first + gap:
                y = 7.75 - step * (j + 1)
                c.segment((x - 1.05, y), (x + (0.35 if j == LINES - 1 else 1.05), y), color="muted", width=1.8)
        if k < 3:
            c.arrow((x + 1.5, 5.25), (x + 2.42, 5.25), color="ink", width=1.4)
        words(c, x, 1.55, note)
