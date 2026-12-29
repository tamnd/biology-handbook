"""M1, Chapter 7, fig:m1-07-stagger (section 3). Rods shifted by 67 nm give a fibril its bands."""

from _m1_07 import inch, rod, say, tint, w
from bhb.figlib import figure

W, H = w(1), 2.72
D = 0.56                       # one step of 67 nm on the page
LONG = 300 / 67 * D            # a rod of 300 nm
GAP = 5 * D - LONG
X0, X1 = 0.02, W - 0.02


@figure("m1-07-stagger", size=(W, H), aspect="equal",
        alt="Five rows of long thin rods, drawn as arrows from N to C. Each row is shifted to the right by one step of 67 nanometres against the row above. In a row "
            "the next rod begins after a short gap. Below, a strip shows the bands: dark where four rods lie over each other, light where five do. One step is marked "
            "as 67 nanometres, with a gap of 36 and an overlap of 31 nanometres. One rod is marked as 300 nanometres.")
def stagger(c):
    inch(c, W, H, 0.17)
    top, pitch, h = 2.42, 0.185, 0.055
    first = 0.62                                    # the N end of the marked rod in the top row
    low = top - 4 * pitch - 0.12
    y0, y1 = 0.72, 1.12                             # the strip of bands
    k0 = [first + m * D for m in range(-6, 12)]
    c.path([(X0, y0), (X1, y0), (X1, y1), (X0, y1)], closed=True, fill="white", color=None)
    for x in k0:                                    # a gap ends where a rod begins
        a, b = max(x - GAP, X0), min(x, X1)
        if b > a:
            c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, fill=tint("ink", 0.45), color=None)
    c.path([(X0, y0), (X1, y0), (X1, y1), (X0, y1)], closed=True, color="ink", width=0.8)
    for row in range(5):
        y = top - row * pitch
        for m in range(-2, 3):
            a = first + row * D + 5 * m * D
            b = a + LONG
            if b < X0 or a > X1:
                continue
            hot = row == 0 and m == 0
            if a >= X0 and b <= X1:
                rod(c, a, b, y, h, 0.10, fill="accent" if hot else None, color="accent" if hot else "protein")
            else:                                   # a rod that leaves the picture is cut at the border
                p, q = max(a, X0), min(b, X1)
                tip = b <= X1
                body = [(p, y - h), (q - 0.10, y - h), (q, y), (q - 0.10, y + h), (p, y + h)] if tip and q - p > 0.1 else \
                       [(p, y - h), (q, y - h), (q, y + h), (p, y + h)] if not tip else [(q - 0.1, y - h), (q, y), (q - 0.1, y + h)]
                c.path(body, closed=True, fill=tint("protein", 0.72), color="protein", width=0.8)
    c.arrow((first, top + 0.17), (first + LONG, top + 0.17), color="ink", width=0.8, both=True)
    say(c, first + LONG / 2, top + 0.33, "one rod, 300 nm")
    say(c, first - 0.02, top + 0.20, "N", pos="left")
    say(c, first + LONG + 0.02, top + 0.20, "C", pos="right")
    a, b, m = first + 4 * D, first + 5 * D, first + 5 * D - GAP
    for x in (a, m, b):
        c.path([(x, low), (x, y1)], color="ink", width=0.7, dash="densely dashed")
        c.path([(x, y0), (x, y0 - 0.30 if x != m else y0 - 0.12)], color="ink", width=0.7)
    say(c, (a + m) / 2, y0 - 0.12, "31")
    say(c, (m + b) / 2, y0 - 0.12, "36")
    c.arrow((a, y0 - 0.27), (b, y0 - 0.27), color="ink", width=0.8, both=True)
    say(c, (a + b) / 2, y0 - 0.42, "67 nm")
    say(c, a - 0.10, y0 - 0.14, "five rods: light", pos="left")
    say(c, b + 0.10, y0 - 0.14, "four rods: dark", pos="right")
