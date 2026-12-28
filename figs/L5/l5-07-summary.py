"""L5, Chapter 7, fig:l5-07-summary (summary.md). From a sound or a shape to a name with a mark for how sure it is, and to a
count of ten minutes."""

from _l5_07 import DARK, PALE, lines, put, w
from bhb.figlib import figure, tint

W, H = w(1), 3.2


def card(c, x, y, wide, high, words, fill="white", color="ink"):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.06, color=color, width=0.9, fill=fill)
    n = len(words)
    lines(c, x, y + 0.165 * (n - 1) / 2, words)


@figure("l5-07-summary", size=(W, H), aspect="equal",
        alt="A diagram from the top to the bottom. Two boxes at the top: seen, with size and shape, field marks, movement;"
            " heard, with words, pitch and pace, a sound picture. Arrows lead from both to a red box in the middle: a name"
            " and how sure, 1, 2 or 3. A dashed arrow leads to it from a box on the right: an app, a hint to test. From the"
            " red box an arrow leads down to a box: ten minutes at one place, with the time and the weather.")
def summary(c):
    c.view(0, W, 0, H)
    card(c, 0.95, 2.42, 1.62, 0.98, [r"\textbf{seen}", "size and shape", "field marks", "movement"])
    card(c, 2.85, 2.42, 1.62, 0.98, [r"\textbf{heard}", "words", "pitch and pace", "a sound picture"])
    card(c, 4.53, 1.38, 1.3, 0.62, [r"\textbf{an app}", "a hint to test"], color="muted")
    card(c, 1.9, 1.38, 1.9, 0.62, [r"\textbf{a name}", "and how sure: 1, 2 or 3"], fill=tint("accent", 0.88), color="accent")
    card(c, 1.9, 0.38, 2.9, 0.62, [r"\textbf{ten minutes at one place}", "with the time and the weather"], fill=PALE)
    c.arrow((1.15, 1.9), (1.5, 1.72), color="ink")
    c.arrow((2.65, 1.9), (2.3, 1.72), color="ink")
    c.path([(3.85, 1.38), (2.9, 1.38)], color="mutedtext", width=1.0, dash="dashed", arrow="->")
    c.arrow((1.9, 1.05), (1.9, 0.72), color="ink")
    put(c, "sparrow", 4.55, 2.4, 0.95).shadow(DARK)
    c.segment((4.05, 2.4), (5.05, 2.4), color="muted", width=0.8)
