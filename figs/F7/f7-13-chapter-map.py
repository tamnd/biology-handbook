"""F7, Chapter 13, fig:f7-13-chapter-map. The six sections in three rows."""

from _f7_13 import BROWN, CODE, PALE, YELLOW, antibody, band, blob, box, card, inch, lines, slab, well  # noqa: F401
from bhb.figlib import figure

W, H = 1.36, 0.98


def hand(c, x, y):
    blob(c, x - 0.12, y - 0.12, 0.11, "series1", seed=2)
    antibody(c, x, y - 0.02, 0.32)


def blot(c, x, y):
    c.rounded_rect(x - 0.36, y - 0.2, x + 0.36, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.17, y + 0.02, 0.33, 0.26)
    band(c, x + 0.17, y + 0.02, 1.0, 0.26)


def yellow(c, x, y):
    for k, f in enumerate(("#FBF3CC", "#F7E48C", YELLOW)):
        well(c, x + 0.3 * (k - 1), y - 0.18, 0.2, 0.36, 0.65, f)


def brown(c, x, y):
    slab(c, x, y + 0.02, 0.25, n=34)


def lanes(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.2, x + 0.42, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.2, y, 1, 0.3)
    c.segment((x, y - 0.17), (x, y + 0.17), color="muted", width=0.6)
    c.text((x + 0.21, y), "?", color="series2")


def trust(c, x, y):
    for r in range(4):
        for k in range(9):
            good = k < 5
            box(c, x - 0.45 + 0.1 * k, y - 0.2 + 0.1 * r, x - 0.37 + 0.1 * k, y - 0.12 + 0.1 * r, fill="series1" if good else ("series2" if r == 0 else "white"), color="muted", width=0.5)


ROWS = [
    ("The|molecule", [(1.52, W, "1", "a hand for one shape", hand)]),
    ("Three|uses", [(1.52, W, "2", "a blot", blot), (2.96, W, "3", "a yellow well", yellow), (4.4, W, "4", "a brown stain", brown)]),
    ("Trust", [(1.88, 2.08, "5", "the cell without X", lanes), (4.04, 2.08, "6", "what a yes is worth", trust)]),
]


@figure(
    "f7-13-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with six numbered boxes in three rows. The molecule: 1 a hand for one shape. Three uses: 2 a blot, "
        "3 a yellow well, 4 a brown stain. Trust: 5 the cell without X, 6 what a yes is worth."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for x, w, n, words, icon in stops:
            if k == 0:
                x, w = 2.96, 4.24
            card(c, x - w / 2, y - H / 2, x + w / 2, y + H / 2)
            c.text((x - w / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
            if k == 1:
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
        if k == 0:
            for x in (1.52, 2.96, 4.4):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
