"""F9, Chapter 4, fig:f9-04-fifteen-words. The name of 1725 in fifteen words, and page 380 of Species Plantarum, 1753,
in layout: the phrase in the text, the second word in the margin. Grey bars stand for text that is left out."""

from _f9_04 import CODE, bars, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
ROWS = [["Sena", "spuria", "arborea"], ["spinosa", "folijs", "alatis"], ["ramosis", "seu"], ["decompositis", "flore"],
        ["ex", "luteo", "\\&", "rubro"], ["specioso"]]


def width(word):
    return 0.16 + 0.068 * len(word.replace("\\", ""))


@figure("f9-04-fifteen-words", size=(W, H), aspect="equal", alt="Left: the name of 1725 as fifteen small boxes with one Latin word in each, from Sena to specioso. "
             "Right: the layout of page 380 of 1753, with pulcherrima in the margin, POINCIANA aculeis geminis "
             "at the top, one line marked as the book of Merian and one as the Malabar book. Below stand two "
             "boxes: Poinciana pulcherrima.")
def fifteen_words(c):
    assert sum(len(r) for r in ROWS) == 15
    c.view(0, W, 0, H)
    words(c, 0.04, 3.27, ["Sloane, 1725"], color="ink", pos="right")
    for k, row in enumerate(ROWS):
        x = 0.05
        for word in row:
            wd = width(word)
            box(c, x + wd / 2, 2.88 - 0.38 * k, wd, 0.26, [word], fill="white")
            x += wd + 0.07
    words(c, 0.04, 0.62, ["fifteen words"], pos="right")
    # the page of 1753
    x0, x1, y0, y1 = 2.3, W - 0.03, 0.78, 3.12
    words(c, x0, 3.27, ["Linnaeus, 1753, page 380"], color="ink", pos="right")
    rect(c, x0, y0, x1, y1, color="muted")
    xt = x0 + 0.98
    c.segment((xt - 0.1, y0 + 0.06), (xt - 0.1, y1 - 0.06), color="light", width=0.6)
    bars(c, xt, x1 - 0.12, 2.98, 2)
    y = 2.7
    box(c, x0 + 0.46, y, 0.8, 0.22, ["pulcherrima"], color="accent", fill=tint("accent", 0.8), width=1.2)
    box(c, xt + 0.43, y, 0.86, 0.22, ["POINCIANA"], fill="white", color="ink", width=1.2)
    words(c, xt + 0.9, y, ["aculeis geminis"], color="ink", pos="right")
    bars(c, xt + 0.1, x1 - 0.12, 2.47, 4, step=0.085)
    for yy, name, book in ((1.98, "Flos pavonis", "the book of Merian"),
                           (1.54, "Tsietti-mandaru", "the Malabar book")):
        words(c, xt, yy, [name], color="ink", pos="right")
        words(c, xt + 0.12, yy - 0.17, [book], pos="right")
    bars(c, xt, x1 - 0.12, 1.12, 3)
    words(c, x0 + 0.46, 2.38, ["the word in", "the margin"], step=0.14)
    # the two words
    words(c, x0, 0.32, ["two words"], pos="right")
    box(c, 3.63, 0.32, 0.86, 0.28, ["Poinciana"], fill="white", color="ink", width=1.2)
    box(c, 4.65, 0.32, 0.96, 0.28, ["pulcherrima"], fill=tint("accent", 0.8), color="accent", width=1.2)
