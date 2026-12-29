"""A2, Chapter 1, fig:a2-01-opening-plate (index.md). A call: the pain is on the left, and two sheets show two places."""

from _a2_01 import FAINT, phone, say, star, trunk, w
from _a2_body import Body
from bhb.figlib import figure

W, H = w(1), 2.85


def sheet(c, x0, x1, u, words):
    c.rounded_rect(x0, 0.30, x1, H - 0.03, 0.06, color="ink", width=1.0)
    m = (x0 + x1) / 2
    b = Body(c, at=(m, 0.36), s=2.85 / 1000, about=(0, 905))
    trunk(c, b, 905)
    star(c, *b.p(u, 1085), 0.13)
    say(c, m, 0.14, words)


@figure("a2-01-opening-plate", size=(W, H), aspect="equal", alt="A telephone with the words of a caller, and two sheets with a body seen from the front. The star for the pain is on one side on the first sheet and on the other side on the second.")
def plate(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.03, 1.60, 1.52, 2.60, 0.12, color="ink", width=0.9, fill=FAINT)
    c.polygon([(0.52, 1.61), (0.80, 1.61), (0.60, 1.34)], fill=FAINT, color=None)
    c.path([(0.52, 1.60), (0.60, 1.34), (0.80, 1.60)], width=0.9)
    for k, one in enumerate(("“It hurts here,", "on the left,", "below the ribs.”")):
        say(c, 0.775, 2.34 - 0.24 * k, one)
    phone(c, 0.62, 0.96, 1.7, 24)
    sheet(c, 1.72, 3.43, -80, "sheet 1")
    sheet(c, 3.56, 5.27, 80, "sheet 2")
