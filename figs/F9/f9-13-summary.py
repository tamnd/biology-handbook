"""F9, Chapter 13, fig:f9-13-summary (summary.md). The two roads of the chapter and three questions."""

from _f9_13 import FAINT, SHADE, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.5
B, G = 0.86, 0.10
TOP = [("1977", "read by", "one group"), ("1996", "read by", "many"), ("2001", "two", "drafts"), ("2022", "no gap", "")]
LOW = [("1965", "a book of", "sequences"), ("1971", "a bank of", "structures"), ("1994", "a blind", "test"), ("2020", "a program", "predicts")]


@figure("f9-13-summary", size=(W, H), aspect="equal",
        alt="Two rows of boxes that meet at the right. Upper row, letters: read by one group, 1977; read by many, 1996; two drafts, 2001; no gap, 2022. Lower row, "
        "shapes: a book of sequences, 1965; a bank of structures, 1971; a blind test, 1994; a program that predicts, 2020. An arrow leads from both rows to a "
        "last box with the words: who was asked, who is named, what was measured.")
def summary(c):
    c.view(0, W, 0, H)
    for y, title, row in ((1.38, "letters", TOP), (0.10, "shapes", LOW)):
        head(c, 0.04, y + 0.96, title, pos="right")
        for k, (year, one, two) in enumerate(row):
            x = 0.04 + k * (B + G)
            c.rounded_rect(x, y, x + B, y + 0.78, 0.06, fill=FAINT, color="ink", width=0.9)
            head(c, x + B / 2, y + 0.62, year)
            for j, t in enumerate(t for t in (one, two) if t):
                say(c, x + B / 2, y + 0.39 - 0.19 * j, t)
            if k < 3:
                c.arrow((x + B, y + 0.39), (x + B + G, y + 0.39), color="ink", width=1.0)
    e = 0.04 + 4 * B + 3 * G
    x = e + 0.26
    for y, v in ((1.77, 1.52), (0.49, 0.74)):
        c.arrow((e, y), (x, v), color="accent", width=1.3)
    c.rounded_rect(x, 0.36, W - 0.03, 1.90, 0.06, fill=SHADE, color="accent", width=1.3)
    for y, a, b in ((1.68, "who was", "asked?"), (1.22, "who is", "named?"), (0.76, "what was", "measured?")):
        say(c, (x + W - 0.03) / 2, y, a)
        say(c, (x + W - 0.03) / 2, y - 0.19, b)
