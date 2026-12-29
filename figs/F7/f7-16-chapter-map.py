"""F7, Chapter 16, fig:f7-16-chapter-map. The six teaching sections of the chapter."""

from _f7_16 import CODE, PALE, band, card, check, cross, inch, lines, say, sheet  # noqa: F401
from bhb.figlib import figure

W, H = 1.42, 1.0


def legend(c, x, y):
    sheet(c, x - 0.4, y - 0.18, x + 0.4, y + 0.22)
    for k in range(3):
        c.segment((x - 0.32, y + 0.12 - 0.12 * k), (x + 0.2, y + 0.12 - 0.12 * k), color="muted", width=1.0)
    c.segment((x - 0.32, y - 0.12), (x + 0.1, y - 0.12), color="series2", width=1.3)


def checklist(c, x, y):
    for k in range(3):
        check(c, x - 0.28, y + 0.14 - 0.14 * k, 0.06)
        c.segment((x - 0.16, y + 0.14 - 0.14 * k), (x + 0.28, y + 0.14 - 0.14 * k), color="muted", width=1.0)


def blot(c, x, y):
    c.rounded_rect(x - 0.34, y - 0.2, x + 0.34, y + 0.2, 0.02, fill=PALE, color="ink", width=0.7)
    band(c, x - 0.16, y + 0.06, 0.9, 0.22)
    band(c, x + 0.16, y + 0.06, 0.9, 0.22)
    c.segment((x, y - 0.2), (x, y + 0.2), color="series2", width=1.2)


def letter(c, x, y):
    c.rounded_rect(x - 0.28, y - 0.2, x + 0.28, y + 0.2, 0.02, fill="white", color="ink", width=0.8)
    for k in range(3):
        c.segment((x - 0.18, y + 0.1 - 0.11 * k), (x + 0.18, y + 0.1 - 0.11 * k), color="muted", width=1.0)


def lane(c, x, y):
    c.rounded_rect(x - 0.34, y - 0.2, x + 0.34, y + 0.2, 0.02, fill=PALE, color="ink", width=0.7)
    band(c, x - 0.18, y, 0.9, 0.22)
    band(c, x + 0.18, y, 0.9, 0.22, color="series2")
    c.text((x + 0.18, y + 0.28), "?", color="series2")


def paper(c, x, y):
    for dx in (-0.12, 0.0, 0.12):
        sheet(c, x + dx - 0.18, y - 0.18, x + dx + 0.18, y + 0.2, fill="#F2EEE2")
    band(c, x + 0.12, y + 0.05, 0.8, 0.18)


STOPS = [
    ("1", "one figure|read back", legend),
    ("2", "what is|left out", checklist),
    ("3", "the same|blot, twice", blot),
    ("4", "letters to|an author", letter),
    ("5", "the missing|control", lane),
    ("6", "one paper,|three figures", paper),
]


@figure(
    "f7-16-chapter-map",
    size=(5.3, 3.5),
    alt=(
        "A map with six numbered cards in two rows. 1 one figure read backwards, a legend with a line under it. "
        "2 what the methods leave out, a checklist. 3 the same blot cut twice, a blot with a splice line. 4 letters "
        "to an author, a letter. 5 the control that is missing, a lane with a question mark. 6 three figures from "
        "one paper, three sheets."
    ))
def chapter_map(c):
    inch(c)
    for i, (n, words, icon) in enumerate(STOPS):
        col = i % 3
        row = i // 3
        x = 0.9 + col * 1.6
        y = -row * 1.5
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.11, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x + 0.07, y + 0.14)
        lines(c, (x, y - H / 2 + 0.17), words, pos="center", align="center")
        if i < 5:
            if col < 2:
                c.arrow((x + W / 2 + 0.02, y), (x + 1.6 - W / 2 - 0.02, y), color="muted", width=1.1)
            elif row == 0:
                c.path([(x, y - H / 2 - 0.02), (x, y - 0.75), (0.9, y - 0.75), (0.9, y - 1.5 + H / 2 + 0.02)],
                       color="muted", width=1.1, arrow="->")
