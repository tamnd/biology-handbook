"""F9, Chapter 11, fig:f9-11-two-trials (Section 3). A form that asks for gains, and plots side by side."""

from _f9_11 import GREEN, STRAW, rect, w, words
from bhb.figlib import figure, tint

SILENT = {3, 8, 9, 14, 17, 21, 26, 28, 33, 35, 40, 46, 47, 52, 57}      # a drawing of the idea, not data
TREATED = tint("accent", 0.4)
PLAIN = tint(GREEN, 0.55)


@figure("f9-11-two-trials", size=(w(1), 2.7), aspect="equal",
        alt="Left: a form with the question how much more, and 59 squares for farms, some with a plus sign, some empty. "
            "Right: 54 plots, each in two halves, and two bars of almost equal length, 960 and 956.")
def two_trials(c):
    c.view(0, 15.87, 0, 8.1)
    words(c, 0.1, 7.7, ["\\textbf{(a)} a form to 59 farms"], pos="right", color="ink")
    words(c, 8.6, 7.7, ["\\textbf{(b)} trials side by side"], pos="right", color="ink")
    # (a)
    rect(c, 0.5, 5.35, 6.9, 7.1, fill=tint(STRAW, 0.8))
    words(c, 3.7, 6.42, ["How much more", "did you harvest?"], color="ink")
    c.path([(1.4, 5.6), (6.0, 5.6)], color="muted", width=0.7)
    for k in range(59):
        x, y = 0.55 + 0.64 * (k % 10), 4.72 - 0.64 * (k // 10)
        rect(c, x, y - 0.5, x + 0.5, y, fill="white", color="muted" if k in SILENT else "ink", width=0.7)
        if k not in SILENT:
            c.path([(x + 0.12, y - 0.25), (x + 0.38, y - 0.25)], color="accent", width=1.3)
            c.path([(x + 0.25, y - 0.38), (x + 0.25, y - 0.12)], color="accent", width=1.3)
    words(c, 3.7, 0.5, ["an empty square: no answer"])
    # (b)
    for k in range(54):
        x, y = 8.75 + 0.775 * (k % 9), 7.1 - 0.5 * (k // 9)
        flip = (k * 5 + k // 9) % 2
        rect(c, x, y - 0.36, x + 0.31, y, fill=TREATED if flip else PLAIN, width=0.55)
        rect(c, x + 0.31, y - 0.36, x + 0.62, y, fill=PLAIN if flip else TREATED, width=0.55)
    full = 6.8 / 1000
    for y, v, f, t in ((2.7, 960, TREATED, "treated"), (1.3, 956, PLAIN, "untreated")):
        rect(c, 8.75, y - 0.3, 8.75 + v * full, y + 0.3, fill=f, width=0.8)
        words(c, 8.95, y, [t], pos="right", color="ink")
        words(c, 8.75 + v * full - 0.15, y, [str(v)], pos="left", color="ink")
    words(c, 12.1, 3.55, ["mean yield, kg per hectare"])
    c.path([(8.75, 0.75), (8.75, 3.15)], color="ink", width=0.8)
