"""F12, Chapter 15, fig:f12-15-by-post (section 6). One letter of about 3,700 is read: 825,927 places of 3,055 million letters (Weedon and others 2021; Nurk and others 2022)."""

from _f12_15 import envelope, say, w
from bhb.figlib import figure

W, H = w(1), 2.70
COLS, ROWS = 74, 50
assert COLS * ROWS == 3700 and round(3_055_000_000 / 825_927, -2) == 3700
X0, Y0, DX, DY = 0.16, 0.12, 0.045, 0.049
RED_AT = (47, 29)


@figure("f12-15-by-post", size=(W, H), aspect="equal",
        alt="A sheet with 3,700 tiny grey dots in 50 rows. One dot is red and has a ring round it. An arrow leads from it to an envelope on the right with the words: this one is read.")
def sheet(c):
    c.view(0, W, 0, H)
    x1, y1 = X0 + DX * (COLS - 1), Y0 + DY * (ROWS - 1)
    c.polygon([(X0 - 0.10, Y0 - 0.08), (x1 + 0.10, Y0 - 0.08), (x1 + 0.10, y1 + 0.08), (X0 - 0.10, y1 + 0.08)], color="ink", width=1.0)
    c.stipple([(X0 + DX * i, Y0 + DY * j) for j in range(ROWS) for i in range(COLS) if (i, j) != RED_AT], 0.020, color="muted")
    p = (X0 + DX * RED_AT[0], Y0 + DY * RED_AT[1])
    c.circle(p, 0.035, fill="accent", color="accent", width=0.8)
    c.circle(p, 0.085, fill=None, color="accent", width=1.4)
    c.arrow((p[0] + 0.10, p[1]), (3.78, p[1]), color="accent", width=1.5)
    envelope(c, 4.45, p[1], 0.72)
    say(c, 4.45, p[1] - 0.58, "this one is read")
    say(c, 4.45, p[1] - 0.80, "of 3,700 letters")
