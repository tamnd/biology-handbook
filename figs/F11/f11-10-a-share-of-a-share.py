"""F11, Chapter 10, fig:a-share-of-a-share. One million rand of goods under two agreements. The 6 percent of 2003 is from
the case study of the convention [@hoodiacase2008]; the royalty rate of 0.5 percent is an example of ours. The levy of 1.5
percent in two halves is from the agreement of 2019 [@schroeder2020]. The program works the sums out and stops if they fail.
"""

from _f11_10 import CODE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

SALES = 1_000_000
ROYALTY = round(SALES * 0.005)
SAN = round(ROYALTY * 0.06)
LEVY = round(SALES * 0.015)
assert (ROYALTY, SAN, LEVY, LEVY // 2) == (5000, 300, 15000, 7500)
H = 0.3


def bar(c, x, y, width, label, fill):
    box(c, x - width / 2, y, x + width / 2, y + H, fill=fill)
    mid(c, x, y + H / 2, label)


@figure("f11-10-a-share-of-a-share", size=(w(1), 3.2), aspect="equal",
        alt="Two chains side by side. Left, hoodia, 2003, three bars that get shorter: sales, 1,000,000 rand; royalty to "
            "the CSIR in our example, 5,000 rand; to the San, 6 percent of it, 300 rand; a note reads, sales never "
            "came. Right, rooibos, 2019: price at the farm gate, 1,000,000 rand; a levy of 1.5 percent, 15,000 rand; "
            "from it two equal boxes, San 7,500 rand and Khoi 7,500 rand; a note reads, paid each year.")
def a_share_of_a_share(c):
    grey, people = tint("ink", 0.85), tint("series1", 0.6)
    a, b = 1.25, 4.04
    c.segment((2.645, 0.05), (2.645, 3.15), color="muted", width=0.7)
    c.text((a, 3.05), "hoodia, 2003", pos="center", size="small")
    c.text((b, 3.05), "rooibos, 2019", pos="center", size="small")
    mid(c, a, 2.78, "sales")
    mid(c, b, 2.78, "price at the farm gate")
    for x in (a, b):
        bar(c, x, 2.35, 2.4, "1,000,000 rand", grey)
        c.segment((x, 2.33), (x, 1.93), color="ink", width=1.2, arrow="->")
        c.segment((x, 1.58), (x, 1.2), color="ink", width=1.2, arrow="->") if x == a else None
    words(c, a + 0.05, 2.21, ("royalty to the CSIR,", "in our example"), step=0.155)
    words(c, b + 0.05, 2.13, "a levy of 1.5 percent")
    bar(c, a, 1.6, 1.3, "5,000 rand", grey)
    bar(c, b, 1.6, 1.3, "15,000 rand", grey)
    words(c, a + 0.05, 1.4, "6 percent of it")
    bar(c, a, 0.87, 0.72, "300 rand", people)
    mid(c, a, 0.7, "the San")
    for d, name in ((-0.6, "the San"), (0.6, "the Khoi")):
        c.segment((b + 0.5 * d, 1.58), (b + d, 1.2), color="ink", width=1.2, arrow="->")
        bar(c, b + d, 0.87, 0.85, "7,500 rand", people)
        mid(c, b + d, 0.7, name)
    c.text((a, 0.3), "sales never came", pos="center", size="footnotesize", color="mutedtext")
    c.text((b, 0.3), "paid each year", pos="center", size="footnotesize", color="mutedtext")
