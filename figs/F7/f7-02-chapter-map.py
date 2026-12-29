"""F7, Chapter 2, fig:f7-02-chapter-map. The seven sections in three rows."""

from _f7_02 import CODE, PALE, WARN, band, card, check, envelope, inch, lines, tube  # noqa: F401
from bhb.figlib import figure

W, H = 1.36, 0.98


def empty(c, x, y):
    tube(c, x - 0.3, y, fill="#CFE3F5", h=0.4)
    c.rounded_rect(x - 0.02, y - 0.2, x + 0.4, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x + 0.19, y - 0.04, 0.5, 0.28, "series2")


def yes(c, x, y):
    c.rounded_rect(x - 0.38, y - 0.2, x + 0.1, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.14, y, 1, 0.32)
    check(c, x + 0.3, y, 0.1)


def no(c, x, y):
    c.rounded_rect(x - 0.38, y - 0.2, x + 0.1, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    c.circle((x + 0.3, y), 0.1, color="ink", width=1.4)
    c.segment((x + 0.23, y - 0.07), (x + 0.37, y + 0.07), color="ink", width=1.4)


def same(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.2, x + 0.42, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    for dx, s in ((-0.24, 0.35), (0.0, 0.7), (0.24, 1.0)):
        band(c, x + dx, y + 0.08, s, 0.2)
        band(c, x + dx, y - 0.1, 0.7, 0.2, "muted")


def hidden(c, x, y):
    envelope(c, x, y, 0.56, 0.36)


def lot(c, x, y):
    for r in range(4):
        for k in range(7):
            on = (r, k) in ((0, 2), (1, 5), (2, 0), (2, 3), (3, 6))
            c.circle((x - 0.36 + 0.12 * k, y + 0.18 - 0.12 * r), 0.045, fill="series1" if on else "white", color="ink", width=0.6)


ROWS = [
    ("The|signal", [("1", "empty lane", empty), ("2", "must say yes", yes), ("3", "must say no", no)]),
    ("Amount,|reader,|place", [("4", "same amount", same), ("5", "hidden names", hidden), ("6", "by lot", lot)]),
]


@figure(
    "f7-02-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with seven numbered boxes in three rows. The signal: 1 empty lane, 2 must say yes, 3 must say no. "
        "Amount, reader, place: 4 same amount, 5 hidden names, 6 by lot. All together: 7 one control for one doubt, "
        "a wide box with seven tubes, each under a question mark."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
            c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
    y = -2.4
    lines(c, (-0.02, y), "All|together", pos="right", align="left", gap=0)
    card(c, 1.52 - W / 2, y - H / 2, 1.52 + 2.88 + W / 2, y + H / 2)
    c.text((1.52 - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{7}")
    fills = ("white", "#CFE3F5", "series1", WARN, "#C3C8D0", "white", "#E9D9B4")
    for i, f in enumerate(fills):
        x = 2.96 + 0.42 * (i - 3)
        tube(c, x, y + 0.02, fill=None if f == "white" else f, h=0.34, w=0.15)
        c.text((x, y + 0.33), "?", color="series2")
    c.text((2.96, y - H / 2 + 0.13), r"\strut one control for one doubt")
