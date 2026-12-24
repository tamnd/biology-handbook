"""F1, Chapter 11, fig:summary. The four numbers of the chapter on one card. Your own cells number about 30

trillion. Red blood cells are about 84 per cent of that count. The bacteria number about 38 trillion, almost all in
the colon. The ratio of bacteria to your cells is about 1.3 to one. Values from Sender, Fuchs and Milo
[senderfuchs2016].
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def _panel(c, x0, y0, x1, y1, big, small):
    c.rounded_rect(x0, y0, x1, y1, 1.0, color="ink", width=1.0, fill=tint("ink", 0.96))
    cx = (x0 + x1) / 2
    c.text((cx, y0 + (y1 - y0) * 0.62), big, pos="center", size="normalsize")
    c.text((cx, y0 + (y1 - y0) * 0.28), small, pos="center", size="footnotesize", color="mutedtext")


@figure("f1-11-summary", size=(w(1), 2.2), aspect="auto",
        alt="Four panels on one card. The first reads about 30 trillion, your own cells. The second reads about 84"
            " per cent, red blood cells. The third reads about 38 trillion, bacteria, almost all in the colon. The"
            " fourth reads about 1.3 to one, bacteria to your cells. These are the four numbers of the chapter.")
def summary(c):
    w_, h_, gap = 46, 22, 4
    _panel(c, 0, 0, w_, h_, "about 30 trillion", "your own cells")
    _panel(c, w_ + gap, 0, 2 * w_ + gap, h_, "about 84 per cent", "red blood cells")
    _panel(c, 0, -(h_ + gap), w_, -gap, "about 38 trillion", "bacteria, almost all in the colon")
    _panel(c, w_ + gap, -(h_ + gap), 2 * w_ + gap, -gap, "about 1.3 to one", "bacteria to your cells")
