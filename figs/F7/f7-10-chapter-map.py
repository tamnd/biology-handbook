"""F7, Chapter 10, fig:f7-10-chapter-map. The eight sections in three rows."""

from _f7_10 import BLUE, CODE, GREEN, ORANGE, PALE, SHADE, Worm, at, barrel, bow, card, colony, gene, head, inch, lines, ring, rod, say, touch  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.6


def ends(c, x, y):
    c.path([(x - 0.42, y + 0.05), (x - 0.02, y + 0.05), (x - 0.02, y), (x - 0.2, y), (x - 0.2, y - 0.05), (x - 0.42, y - 0.05)], width=0.9, fill=SHADE)
    c.path([(x + 0.42, y + 0.05), (x + 0.05, y + 0.05), (x + 0.05, y), (x - 0.13, y), (x - 0.13, y - 0.05), (x + 0.42, y - 0.05)], width=0.9, color=BLUE, fill="white")


def spots(c, x, y):
    for u, k in ((-0.27, "blue"), (0, "white"), (0.27, "green")):
        colony(c, x + u, y, 0.09, k)


def worm(c, x, y):
    touch(Worm(c, x, y, 1.0, fat=0.12, gut=False), 0.028, GREEN, 0.8)


def checks(c, x, y):
    ring(c, x - 0.22, y, 0.15, insert=1, w=0.06, mark=False, start=False)
    ring(c, x + 0.22, y, 0.15, insert=-1, w=0.06, mark=False, start=False)


def label(c, x, y):
    rod(c, x, y, 0.8, 0.32)
    c.circle((x - 0.24, y), 0.055, fill=GREEN, color="ink", width=0.7)
    c.circle((x + 0.24, y), 0.055, fill="white", color="ink", width=0.7, dash="dashed")


def sizes(c, x, y):
    for k, r in enumerate((0.05, 0.1, 0.17)):
        c.circle((x - 0.3 + 0.27 * k, y), r, fill=PALE, color="ink", width=0.9)


def wrong(c, x, y):
    colony(c, x - 0.16, y, 0.09)
    say(c, x + 0.16, y, "?")


ROWS = (
    ("Make|many", (("1", "a carrier", lambda c, x, y: ring(c, x, y, 0.19, insert=1)), ("2", "ends that fit", ends), ("3", "colonies", spots))),
    ("See and|doubt", (("4", "a glow", worm), ("5", "four checks", checks), ("6", "the label", label))),
    ("Look|back", (("7", "other sizes", sizes), ("8", "wrong ideas", wrong))),
)


@figure(
    "f7-10-chapter-map",
    size=(W, H),
    alt=(
        "A map with eight numbered boxes in three rows. Make many: 1 a carrier, with a ring; 2 ends that fit, with two pieces with steps at their ends; 3 colonies, with a blue, a white and a green spot. "
        "See and doubt: 4 a glow, with a worm; 5 four checks, with two rings whose blue pieces point in opposite ways; 6 the label, with a rod-shaped cell and a green spot at one end. "
        "Look back: 7 other sizes, with three circles; 8 wrong ideas, with a white spot and a question mark. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c, W, H)
    bw, bh, x0 = 1.36, 1.04, 0.92
    for r, (name, cells) in enumerate(ROWS):
        y0 = H - 0.06 - (r + 1) * bh - r * 0.17
        lines(c, (0.42, y0 + bh / 2), name)
        for k, (num, word, icon) in enumerate(cells):
            x = x0 + k * (bw + 0.1)
            card(c, x, y0, x + bw, y0 + bh)
            head(c, x + 0.12, y0 + bh - 0.14, num)
            icon(c, x + bw / 2, y0 + 0.62)
            say(c, x + bw / 2, y0 + 0.2, word)
        if r < 2:
            c.arrow((0.42, y0 + 0.2), (0.42, y0 - 0.37), width=1.2)
