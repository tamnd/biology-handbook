"""G2, Chapter 5, fig:g2-05-chapter-map. The six teaching sections in four rows."""

from _g2_05 import CODE, DNA1, DNA2, PLUM, RNA, boxes, bubble, card, dna, hairpin, inch, pol, ribosome, say, sigma, thread  # noqa: F401
from bhb.figlib import figure

W, H = 1.55, 0.78


def message(c, x, y):
    thread(c, [(x - 0.5, y - 0.02), (x - 0.2, y), (x + 0.2, y - 0.02), (x + 0.5, y + 0.03)])
    ribosome(c, x - 0.12, y, 0.62)
    ribosome(c, x + 0.22, y, 0.62)


def strand(c, x, y):
    bubble(c, x - 0.55, x - 0.35, x + 0.35, x + 0.55, y, h=0.1, ends=False)
    c.path([(x - 0.18, y - 0.06), (x + 0.16, y - 0.06)], color=RNA, width=1.8)


def place(c, x, y):
    boxes(c, x - 0.25, x + 0.15, y)
    dna(c, x - 0.55, x + 0.55, y, ends=False)


def finder(c, x, y):
    boxes(c, x - 0.25, x + 0.15, y - 0.06)
    dna(c, x - 0.55, x + 0.55, y - 0.06, ends=False)
    sigma(c, x - 0.25, x + 0.15, y - 0.06, h=0.12)


def way(c, x, y):
    pol(c, x, y, 0.5)
    dna(c, x - 0.55, x + 0.55, y, ends=False)
    thread(c, [(x + 0.05, y - 0.02), (x - 0.12, y - 0.16), (x - 0.5, y - 0.13)])


def three(c, x, y):
    for k in range(3):
        pol(c, x - 0.42 + 0.42 * k, y, 0.38)
        c.text((x - 0.42 + 0.42 * k, y), ("I", "II", "III")[k])


ROWS = [
    ("A message", [("1", "a short life", message), ("2", "one strand", strand)]),
    ("The place", [("3", "promoter", place), ("4", "sigma", finder)]),
    ("The way", [("5", "start, grow, stop", way)]),
    ("In a nucleus", [("6", "three machines", three)]),
]


@figure(
    "g2-05-chapter-map",
    size=(5.29, 3.6),
    alt=(
        "A map with six numbered boxes in four rows, joined by arrows from the top to the bottom. A message: 1 a short life and 2 one strand. "
        "The place: 3 promoter and 4 sigma. The way: 5 start, grow, stop. In a nucleus: 6 three machines. "
        "Each box holds a small drawing of its subject."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 0.93
        c.text((-0.02, y), r"\strut " + title, pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 2.2 + i * 1.8
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.09)
            say(c, x, y - H / 2 + 0.13, words)
        if k < 3:
            c.arrow((2.2, y - H / 2 - 0.01), (2.2, y - 0.93 + H / 2 + 0.02), color="muted", width=1.2)
