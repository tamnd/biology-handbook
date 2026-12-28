"""F12, Chapter 16, fig:f12-16-seven-pens (section 1). A headline taken apart, one colour for each question."""

from _f12_16 import PENS, pen, say, w
from bhb.figlib import figure

W, H = w(1), 2.66


def u(n, words):
    """Words with a line of the colour of pen n under them, and the number of the pen."""
    p = PENS[n - 1]
    return r"\textcolor{" + p + r"}{\underline{\textcolor{ink}{" + words + r"}}\,\textbf{" + str(n) + "}}"


STORY = [u(2, "Twenty-four") + " " + u(1, "office workers in one town"),
         "drank a cup of mango-leaf tea each day.",
         "After four weeks their back pain had",
         "fallen " + u(4, "by half") + ". It is " + u(6, "the first study"),
         "of its kind. " + u(5, "A maker of tea paid") + " for it.",
         "``" + u(7, "Drink a cup a day") + ",'' says the firm."]
ASK = ["who?", "how many?", "compared with what?", "how big?", "who paid?", "who repeated it?", "what now?"]


@figure("f12-16-seven-pens", size=(W, H), aspect="equal",
        alt="A drawing of a newspaper cutting with the made-up story of the mango-leaf tea. Six pieces are underlined, each in its own colour and with its number: 1 office workers in one town, "
            "2 twenty-four, 4 by half, 5 a maker of tea paid, 6 the first study, 7 drink a cup a day. At the number 3 is an empty dashed box with a question mark. At the right are seven pens "
            "with the questions: 1 who, 2 how many, 3 compared with what, 4 how big, 5 who paid, 6 who repeated it, 7 what now.")
def pens(c):
    c.view(0, W, 0, H)
    x1 = 3.06
    c.polygon([(0.04, 0.10), (0.42, 0.05), (0.95, 0.11), (1.60, 0.05), (2.30, 0.10), (2.76, 0.05), (x1, 0.09), (x1 - 0.03, 1.10), (x1, H - 0.08), (2.10, H - 0.04), (1.20, H - 0.08), (0.05, H - 0.04),
               (0.07, 1.40)], fill="white", color="ink", width=1.0)
    c.text((0.18, H - 0.27), r"\strut\textbf{Mango-leaf tea halves back pain}", pos="right")
    c.segment((0.18, H - 0.45), (x1 - 0.14, H - 0.45), color="ink", width=0.6)
    for k, words in enumerate(STORY):
        say(c, 0.18, H - 0.62 - 0.245 * k, words, pos="right")
    c.path([(0.42, 0.20), (1.72, 0.20), (1.72, 0.46), (0.42, 0.46)], closed=True, color=PENS[2], width=1.1, dash="dashed")
    say(c, 1.07, 0.33, r"\textbf{?}", color=PENS[2])
    say(c, 0.29, 0.33, r"\textbf{3}", color=PENS[2])
    for k, (p, words) in enumerate(zip(PENS, ASK, strict=True)):
        y = H - 0.27 - 0.345 * k
        pen(c, 3.86, y + 0.07, 3.28, y - 0.07, p, 0.075)
        say(c, 3.96, y, r"\textbf{" + str(k + 1) + r"}~~" + words, pos="right")
