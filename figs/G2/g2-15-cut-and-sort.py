"""G2, Chapter 15, fig:g2-15-cut-and-sort (section 3). From cells to a catalogue of words, in five steps."""

from _g2_15 import GREY, WATER, head, inch, rod_cell, say, scissors, spots, w
from bhb.figlib import figure, tint

W, H = w(1), 2.50
PANELS = 5
PW = W / PANELS
WORDS = ("AAUACG", "UUCCCG", "UACACACCG")


def piece(c, x, y, long, last=True):
    c.path([(x, y), (x + long, y)], color="rna", width=2.2)
    if last:
        c.circle((x + long, y), 0.045, n=20, fill="ink", color="ink", width=0.5)


@figure("g2-15-cut-and-sort", size=(W, H), aspect="equal",
        alt="Five panels in a row. 1, label: a flask with cells and small dots of phosphorus-32. 2, cut: a long strand of RNA with scissors after each letter G, and short pieces below. 3, spread: a square sheet "
            "with two arrows at a right angle and pieces that lie at different places. 4, film: a dark-edged film with a cloud of spots. 5, list: a sheet with short words, each ending in G: AAUACG, UUCCCG, "
            "UACACACCG.")
def strip(c):
    inch(c, W, H)
    for k, name in enumerate(("1  label", "2  cut", "3  spread", "4  film", "5  list")):
        head(c, PW * (k + 0.5), H - 0.12, name)
        if k:
            c.path([(PW * k, 0.05), (PW * k, H - 0.05)], color="light", width=0.6)
    # 1: a flask
    x = PW * 0.5
    out = [(x - 0.10, 2.10), (x - 0.10, 1.70), (x - 0.42, 0.86), (x - 0.38, 0.76), (x + 0.38, 0.76), (x + 0.42, 0.86), (x + 0.10, 1.70), (x + 0.10, 2.10)]
    c.path([(x - 0.25, 1.30), (x - 0.42, 0.86), (x - 0.38, 0.76), (x + 0.38, 0.76), (x + 0.42, 0.86), (x + 0.25, 1.30)], closed=True, fill=WATER, color=None)
    c.path(out, color="ink", width=1.1)
    c.path([(x - 0.14, 2.12), (x + 0.14, 2.12)], color="ink", width=1.6)
    for a, b, g in ((-0.17, 0.92, 20), (0.16, 0.90, -30), (0.0, 1.10, 70), (-0.10, 1.22, -10), (0.14, 1.18, 30)):
        rod_cell(c, x + a, b, 0.17, 0.08, width=0.7, angle=g)
    for a, b in ((-0.30, 0.86), (-0.02, 0.85), (0.29, 0.84), (-0.17, 1.08), (0.13, 1.04), (0.02, 1.25), (0.26, 1.00)):
        c.circle((x + a, b), 0.022, n=14, fill="accent", color=None)
    say(c, x, 0.46, r"cells with")
    say(c, x, 0.25, r"${}^{32}$P")
    # 2: cut after each G
    x = PW + 0.12
    y = 1.62
    c.path([(x, y), (x + 0.84, y)], color="rna", width=2.2)
    for k, u in enumerate((0.24, 0.50, 0.80)):
        c.circle((x + u, y), 0.045, n=20, fill="ink", color="ink", width=0.5)
        if k < 2:
            scissors(c, x + u + 0.075, y + 0.19, 0.155)
    say(c, x + 0.02, y + 0.16, "$5'$")
    say(c, x + 0.80, y + 0.16, "$3'$")
    for a, b, n in ((0.02, 1.24, 0.24), (0.44, 1.10, 0.22), (0.16, 0.90, 0.30)):
        piece(c, x + a, b, n)
    say(c, PW * 1.5, 0.46, "after each G")
    c.circle((PW * 1.5 - 0.16, 0.25), 0.045, n=20, fill="ink", color="ink", width=0.5)
    say(c, PW * 1.5 - 0.06, 0.25, "= G", "right")
    # 3: the sheet and the two directions
    x = PW * 2 + 0.24
    c.path([(x, 0.86), (x + 0.72, 0.86), (x + 0.72, 1.86), (x, 1.86)], closed=True, fill="white", color="ink", width=0.9)
    for a, b in ((0.12, 0.24), (0.34, 0.16), (0.24, 0.50), (0.46, 0.42), (0.18, 0.78), (0.44, 0.72)):
        piece(c, x + a, 0.86 + b, 0.12)
    c.arrow((x, 0.74), (x + 0.72, 0.74), color="ink", width=1.3)
    c.arrow((x - 0.10, 0.86), (x - 0.10, 1.86), color="ink", width=1.3)
    say(c, x + 0.36, 0.60, "1")
    say(c, x - 0.16, 1.98, "2")
    say(c, PW * 2.5, 0.25, "two fields")
    # 4: the film
    x = PW * 3 + 0.12
    c.path([(x, 0.76), (x + 0.82, 0.76), (x + 0.82, 1.86), (x, 1.86)], closed=True, fill=tint("muted", 0.72), color="ink", width=2.2)
    for a, b, r in spots(5, 24):
        c.circle((x + 0.06 + 0.70 * a, 0.82 + 0.98 * b), 0.022 * r, n=16, fill="ink", color=None)
    say(c, PW * 3.5, 0.46, "each word")
    say(c, PW * 3.5, 0.25, "leaves a spot")
    # 5: the list
    x = PW * 4 + 0.09
    c.path([(x, 0.76), (x + 0.88, 0.76), (x + 0.88, 1.92), (x, 1.92)], closed=True, fill="white", color=GREY, width=0.9)
    for k, a in enumerate(WORDS):
        say(c, x + 0.05, 1.74 - 0.24 * k, a[:-1] + r"\textbf{G}", "right")
    for k in range(2):
        c.path([(x + 0.08, 1.02 - 0.12 * k), (x + 0.62 - 0.14 * k, 1.02 - 0.12 * k)], color="muted", width=1.0)
    say(c, PW * 4.5, 0.46, "one catalogue,")
    say(c, PW * 4.5, 0.25, "some 70 words")
