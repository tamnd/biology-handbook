"""F4, Chapter 2, fig:lind-table. The six treatments of Lind's trial, after six days. Five pairs showed little or no

gain, and the sea water pair grew worse. The pair given citrus recovered. Because all twelve men shared one place, one
diet and one stretch of time, the difference can be laid at the door of the treatments.
"""

from _f4_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A redrawn table of the six treatments in Lind's scurvy trial of 1747, one row for each pair of sailors. The"
       " columns are the pair, the daily treatment, and the outcome after six days. Row one, cider, little change. Row"
       " two, elixir of vitriol, little change. Row three, vinegar, little change. Row four, sea water, worse. Row"
       " five, garlic and mustard paste, little change. Row six, two oranges and a lemon, recovered, with one man fit"
       " for duty and the other nursing the rest. The citrus row is marked with a frame to show it is the pair that"
       " recovered, while the other five rows show little or no gain. A note reads all twelve men shared one place,"
       " one diet and one stretch of time, so the treatments can be compared.")

ROWS = [
    ("1", "cider", "little change"),
    ("2", "elixir of vitriol", "little change"),
    ("3", "vinegar", "little change"),
    ("4", "sea water", "worse"),
    ("5", "garlic and mustard paste", "little change"),
    ("6", "two oranges and a lemon", "recovered"),
]

X_PAIR, X_TREAT, X_OUT = 1.1, 2.0, 7.2
TOP, ROW_H = 7.7, 1.0


@figure("f4-02-lind-table", size=(w(0.85), 3.4), aspect="auto", alt=ALT)
def lind_table(c):
    # header
    c.text((X_PAIR, TOP), "pair", pos="center", size="footnotesize", color="mutedtext")
    c.text((X_TREAT, TOP), "daily treatment", pos="right", size="footnotesize", color="mutedtext")
    c.text((X_OUT, TOP), "after six days", pos="right", size="footnotesize", color="mutedtext")
    c.segment((0.6, TOP - 0.4), (9.6, TOP - 0.4), color="ink", width=1.0)

    for i, (pair, treat, out) in enumerate(ROWS):
        y = TOP - 0.9 - i * ROW_H
        if pair == "6":
            c.rounded_rect(0.5, y - 0.4, 9.7, y + 0.4, 0.1, color="ink", width=1.2)
        c.text((X_PAIR, y), pair, pos="center", size="footnotesize", color="mutedtext")
        c.text((X_TREAT, y), treat, pos="right", size="footnotesize")
        c.text((X_OUT, y), out, pos="right", size="footnotesize")
        if i < len(ROWS) - 1:
            c.segment((0.6, y - 0.5), (9.6, y - 0.5), color="muted", width=0.6)

    c.text((5.0, 0.4), "one place, one diet, one stretch of time for all twelve men",
           pos="center", size="scriptsize", color="mutedtext")
