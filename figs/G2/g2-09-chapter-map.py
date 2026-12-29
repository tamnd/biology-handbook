"""G2, Chapter 9, fig:g2-09-chapter-map. The six teaching sections in four rows."""

from _g2_09 import CODE, EXON, FATE, PLUM, RNA, bar, blob, card, cross, hop, inch, letters, say  # noqa: F401
from bhb.figlib import figure

W, H = 1.62, 0.76


def one(c, x, y):
    letters(c, x - 0.5, y - 0.11, "GAG", step=0.17)
    c.arrow((x - 0.06, y - 0.02), (x + 0.11, y - 0.02), width=1.0)
    letters(c, x + 0.21, y - 0.11, "GTG", step=0.17)


def fates(c, x, y):
    for k, n in enumerate(("silent", "missense", "stop")):
        c.circle((x - 0.32 + 0.32 * k, y), 0.11, fill=FATE[n], color="ink", width=0.9)


def lost(c, x, y):
    letters(c, x - 0.43, y - 0.11, "CCTG", step=0.17)
    letters(c, x + 0.42, y - 0.11, "G", step=0.17)
    c.rounded_rect(x + 0.17, y - 0.11, x + 0.33, y + 0.105, 0.015, color="ink", width=0.8, dash="dashed")


def splice(c, x, y):
    c.path([(x - 0.3, y - 0.06), (x + 0.3, y - 0.06)], color=RNA, width=1.4)
    bar(c, x - 0.55, x - 0.28, y - 0.06, 0.15)
    bar(c, x + 0.28, x + 0.55, y - 0.06, 0.15)
    c.spline(hop((x - 0.28, y + 0.02), (x + 0.28, y + 0.02), 0.13), color="ink", width=1.0, dash="dashed")
    cross(c, x - 0.2, y - 0.06, 0.045)


def outside(c, x, y):
    c.path([(x - 0.55, y - 0.06), (x + 0.55, y - 0.06)], width=1.2)
    bar(c, x - 0.1, x + 0.42, y - 0.06, 0.15)
    blob(c, x - 0.34, y + 0.0, 0.15, 0.1, fill=PLUM, seed=2)
    c.path([(x + 0.5, y - 0.12), (x + 0.5, y + 0.0)], width=1.6)


def report(c, x, y):
    c.rounded_rect(x - 0.2, y - 0.17, x + 0.2, y + 0.19, 0.02, color="ink", width=0.9)
    for k in range(4):
        c.path([(x - 0.14, y + 0.12 - 0.075 * k), (x + (0.14 if k < 3 else 0.02), y + 0.12 - 0.075 * k)], width=0.8)


ROWS = [
    ("The record", [("1", "one letter", one)]),
    ("The codons", [("2", "three fates", fates), ("3", "lost letters", lost)]),
    ("Around them", [("4", "splice sites", splice), ("5", "outside", outside)]),
    ("In use", [("6", "a report", report)]),
]


@figure(
    "g2-09-chapter-map",
    size=(5.29, 3.6),
    alt=(
        "A map with six numbered boxes in four rows, joined by arrows from the top to the bottom. The record: 1 one letter. The codons: "
        "2 three fates and 3 lost letters. Around them: 4 splice sites and 5 outside. In use: 6 a report. Each box holds a small drawing "
        "of its subject."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 0.93
        say(c, -0.02, y, title, pos="right", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 2.05 + i * 1.86
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.06, y + 0.1)
            say(c, x, y - H / 2 + 0.13, words)
        if k < 3:
            c.arrow((2.05, y - H / 2 - 0.01), (2.05, y - 0.93 + H / 2 + 0.02), color="muted", width=1.2)
