"""F1, Chapter 11, fig:summary. The four numbers of the chapter on one card. Your own cells number about 30
trillion. Red blood cells are about 84 per cent of that count. The bacteria number about 38 trillion, almost all in
the colon. The ratio of bacteria to your cells is about 1.3 to one. Values from Sender, Fuchs and Milo
[senderfuchs2016].
"""

from _f1_11 import CODE, trunk, w  # noqa: F401
from bhb.figlib import figure, tint


BOXES = [(0.62, "your cells", ("$\\approx$ 30 trillion", "human cells")),
         (1.97, "the red majority", ("$\\approx$ 84 per cent", "red blood cells")),
         (3.32, "the passengers", ("$\\approx$ 38 trillion", "bacteria, nearly", "all in the colon")),
         (4.67, "the ratio", ("$\\approx$ 1.3 to 1,", "close to one"))]


@figure("f1-11-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a worked step from the chapter. The first panel, your"
            " cells, shows a stack of thirty blocks and reads about thirty trillion human cells. The second, the"
            " red majority, shades about twenty-five of those blocks and reads eighty-four per cent red blood"
            " cells. The third, the passengers, shows a body with the colon shaded and reads about thirty-eight"
            " trillion bacteria, almost all in the colon. The fourth, the ratio, shows a balance with two"
            " near-equal pans and reads about one point three to one, close to one. The picture carries one"
            " lesson from your own cells to the ratio: two honest counts of the same order give a ratio of about"
            " one, not ten.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    # thirty blocks, a trillion cells each; then the 25 red ones shaded
    for x, shaded in ((0.62, 0), (1.97, 25)):
        for i in range(30):
            u, v = x - 0.29 + 0.12 * (i % 5), 0.82 + 0.125 * (i // 5)
            c.polygon([(u, v), (u + 0.1, v), (u + 0.1, v + 0.1), (u, v + 0.1)], color="ink", width=0.6,
                      fill=tint("ink", 0.45 if i < shaded else 0.92))
    trunk(c, 3.32, 0.8, 0.41)
    # a balance that leans a little to the side of the bacteria
    c.segment((4.67, 0.85), (4.67, 1.45), color="ink", width=1.2)
    c.segment((4.52, 0.85), (4.82, 0.85), color="ink", width=1.6)
    c.segment((4.33, 1.42), (5.01, 1.48), color="ink", width=1.2)
    for u, v in ((4.33, 1.42), (5.01, 1.48)):
        c.path([(u - 0.13, v - 0.3), (u, v), (u + 0.13, v - 0.3)], color="ink", width=0.7)
        c.segment((u - 0.16, v - 0.3), (u + 0.16, v - 0.3), color="ink", width=1.4)
