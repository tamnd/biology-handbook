"""F1, Chapter 11, fig:ten-to-one. The old ten to one claim set against the 2016 recount. The recount cut the

bacteria figure by about a factor of three and brought the ratio down to about one. Old estimate from Luckey
[luckey1972]; recount from Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

X0, X1 = 26, 100
MAX = 1.0e14


@figure("f1-11-ten-to-one", size=(w(0.85), 2.2), aspect="auto",
        alt="Two rows compare the old claim and the new count. The top row, labelled the old claim from a 1972"
            " estimate, shows a short bar of human cells at ten to the thirteen and a bar of bacteria ten times"
            " as long at ten to the fourteen, with the ratio ten to one. The bottom row, labelled the 2016"
            " recount, shows a bar of human cells at three times ten to the thirteen and a bar of bacteria only"
            " a little longer at three point eight times ten to the thirteen, with the ratio about one point"
            " three to one. The picture shows that the careful recount cut the bacteria figure by a factor of"
            " about three and brought the ratio down from ten to one to about one.")
def ten_to_one(c):
    def bar(y, value, label, fill):
        xb = X0 + (value / MAX) * (X1 - X0)
        c.rounded_rect(X0, y - 2.4, max(xb, X0 + 0.5), y + 2.4, 1.0, color="ink", width=1.0, fill=fill)
        c.text((X0 - 2, y), label, pos="left", size="footnotesize")

    c.text((X0, 60), "the old claim, from a 1972 estimate", pos="right", size="footnotesize")
    bar(53, 1.0e13, "human cells", tint("ink", 0.85))
    bar(47, 1.0e14, "bacteria", tint("ink", 0.55))
    c.text((X1, 50), "ratio 10 to 1", pos="right", size="footnotesize", color="mutedtext")

    c.text((X0, 30), "the 2016 recount", pos="right", size="footnotesize")
    bar(23, 3.0e13, "human cells", tint("ink", 0.85))
    bar(17, 3.8e13, "bacteria", tint("ink", 0.55))
    c.text((X1, 20), "ratio about 1.3 to 1", pos="right", size="footnotesize", color="mutedtext")
