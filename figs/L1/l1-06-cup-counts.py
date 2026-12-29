"""L1, Chapter 6, fig:l1-06-cup-counts. The cup of the first section, an example with made-up numbers: the count on each
day, and the new fronds of a day against the count in the morning."""

from _l1_06 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

CUP = [10, 13, 17, 22, 28, 37, 48, 62]


@figure("l1-06-cup-counts", size=(w(1), 2.7), panels=2, cols=2, aspect="auto", share=False,
        alt="Two graphs side by side. Panel a: the number of fronds against the day, eight dots at 10, 13, 17, 22, 28, 37,"
            " 48 and 62, which rise more steeply each day. Panel b: the new fronds of a day against the fronds at its"
            " start, seven dots at 3, 4, 5, 6, 9, 11 and 14 new fronds, which lie close to a straight line through zero"
            " with the words 0.3 new for each frond.")
def cup_counts(a, b):
    frame(a, (0, 7), (0, 70), "day", "fronds in the cup", xticks=range(8), yticks=(0, 20, 40, 60))
    for d, n in enumerate(CUP):
        a.point((d, n), color="ink", r=2.2)
    frame(b, (0, 50), (0, 16), "fronds at the start of the day", "new fronds that day", xticks=(0, 10, 20, 30, 40, 50),
          yticks=(0, 5, 10, 15))
    b.segment((0, 0), (50, 15), color="accent", width=1.3)
    for n, m in zip(CUP, CUP[1:]):
        b.point((n, m - n), color="ink", r=2.2)
    b.text((1.5, 12.2), "0.3 new", pos="right", gap=0, color="accent", size="footnotesize")
    b.text((1.5, 10.6), "for each frond", pos="right", gap=0, color="accent", size="footnotesize")
    a.caption = "the count"
    b.caption = "the gain of a day"
