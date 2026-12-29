"""F9, Chapter 12, fig:f9-12-qinghao-strip (04-sweet-wormwood-and-cold-ether.md). Six steps from a line in a book to a pure substance."""

import math

from _f9_12 import FAINT, book, crystals, flask, head, lines, mouse, number, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
WIDE, TALL = 1.66, 1.68


def flame(c, x, y, s):
    c.spline([(x, y), (x - 0.15 * s, y + 0.10 * s), (x - 0.13 * s, y + 0.28 * s), (x - 0.02 * s, y + 0.50 * s), (x + 0.05 * s, y + 0.34 * s), (x + 0.15 * s, y + 0.24 * s), (x + 0.13 * s, y + 0.08 * s)],
             closed=True, fill="accent", color="ink", width=0.9)


def page(c, x, y, wide, tall):
    rect(c, x - wide / 2, y, x + wide / 2, y + tall, fill="white", color="ink", width=1.1)


@figure("f9-12-qinghao-strip", size=(W, H), aspect="equal",
        alt="A strip of six numbered panels in two rows. 1, an old book: the herb in water, pressed and not boiled. 2, a list: 640 recipes and 380 extracts tested. 3, a flask "
        "beside a flame that is crossed out: ether at a low temperature. 4, three mice: sample 191 clears the blood, October 1971. 5, three groups of crystals: Beijing, "
        "Yunnan, Shandong, 1972 and 1973. 6, a page with no names: the paper of 1979.")
def qinghao_strip(c):
    c.view(0, W, 0, H)
    words = [["an old book:", "pressed, not boiled"], ["640 recipes,", "380 extracts"], ["ether at a low", "temperature"], ["sample 191 works,", "October 1971"], ["pure crystals,", "1972 and 1973"],
             ["the paper of 1979"]]
    for k in range(6):
        x0 = 0.04 + (k % 3) * (WIDE + 0.115)
        y0 = H - 0.04 - TALL - (k // 3) * (TALL + 0.11)
        m = x0 + WIDE / 2
        rect(c, x0, y0, x0 + WIDE, y0 + TALL, fill="white", color="muted", width=0.9)
        number(c, x0 + 0.15, y0 + TALL - 0.15, k + 1)
        lines(c, m, y0 + (0.30 if len(words[k]) == 2 else 0.22), words[k], step=0.17)
        z = y0 + 0.52
        if k == 0:
            book(c, m, z + 0.10, 1.10)
        elif k == 1:
            page(c, m, z + 0.02, 0.76, 1.00)
            for j in range(8):
                v = z + 0.93 - 0.115 * j
                c.segment((m - 0.28, v), (m + 0.10, v), color="muted", width=1.0)
                if j == 5:
                    c.circle((m + 0.23, v), 0.04, fill="accent", color="ink", width=0.7)
                else:
                    c.segment((m + 0.19, v - 0.035), (m + 0.27, v + 0.035), color="ink", width=0.9)
                    c.segment((m + 0.19, v + 0.035), (m + 0.27, v - 0.035), color="ink", width=0.9)
        elif k == 2:
            flask(c, m - 0.22, z + 0.05, 1.05, level=0.45)
            flame(c, m + 0.45, z + 0.10, 1.0)
            c.segment((m + 0.23, z + 0.12), (m + 0.67, z + 0.58), color="ink", width=1.8)
            c.segment((m + 0.23, z + 0.58), (m + 0.67, z + 0.12), color="ink", width=1.8)
        elif k == 3:
            for dx, dy in ((0.12, 0.62), (-0.24, 0.30), (0.42, 0.08)):
                mouse(c, m + dx, z + dy, 0.62, fill=FAINT)
        elif k == 4:
            for dx, dy, t in ((-0.34, 0.70, "Beijing"), (0.42, 0.72, "Yunnan"), (0.0, 0.18, "Shandong")):
                crystals(c, m + dx, z + dy + (0.06 if dy > 0.5 else 0.10), 0.62)
                say(c, m + dx, z + dy - (0.18 if dy > 0.5 else 0.12), t)
        else:
            page(c, m, z - 0.08, 0.86, 1.10)
            c.segment((m - 0.24, z + 0.90), (m + 0.24, z + 0.90), color="ink", width=2.0)
            rect(c, m - 0.33, z + 0.62, m + 0.33, z + 0.80, fill=FAINT, color="ink", width=0.8)
            say(c, m, z + 0.71, "no names")
            for j in range(5):
                c.segment((m - 0.33, z + 0.50 - 0.105 * j), (m + (0.33 if j < 4 else 0.05), z + 0.50 - 0.105 * j), color="muted", width=1.0)
