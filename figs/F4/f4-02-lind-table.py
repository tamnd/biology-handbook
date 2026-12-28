"""F4, Chapter 2, fig:lind-table. The six treatments of Lind's trial and what he saw. Four pairs showed little

change, and the cider pair did a little better. The pair given citrus recovered. Because all twelve men shared one place, one
diet and one stretch of time, the difference can be laid at the door of the treatments.
"""

from _f4_fair import box, frame, say, w
from bhb.figlib import figure

ALT = ("A redrawn table of the six treatments in Lind's scurvy trial of 1747, one row for each pair of sailors. The"
       " columns are the pair, the daily treatment, and the outcome. Row one, cider, a little better."
       " Row two, elixir of vitriol, little change. Row three, vinegar, little change. Row four, sea water, little change."
       " Row five, garlic and mustard paste, little change. Row six, two oranges and a lemon, recovered, with one man"
       " fit for duty and the other nursing the rest. The citrus row is marked with a frame to show it is the pair"
       " that recovered, while the other five rows show a small gain at best. A note reads all twelve men shared one"
       " place, one diet and one stretch of time, so the treatments can be compared.")

ROWS = [
    ("1", "cider", "a little better"),
    ("2", "elixir of vitriol", "little change"),
    ("3", "vinegar", "little change"),
    ("4", "sea water", "little change"),
    ("5", "garlic and mustard paste", "little change"),
    ("6", "two oranges and a lemon", "recovered"),
]

SIZE = (w(0.85), 3.3)
PAIR, TREATMENT, OUTCOME = 3.4, 8.0, 31.0
TOP, ROW = 29.6, 3.8


@figure("f4-02-lind-table", size=SIZE, aspect="equal", alt=ALT)
def lind_table(c):
    wide, _ = frame(c, *SIZE)
    say(c, PAIR, TOP, "pair", color="muted")
    say(c, TREATMENT, TOP, "daily treatment", pos="right", color="muted")
    say(c, OUTCOME, TOP, "outcome", pos="right", color="muted")
    c.segment((0.8, TOP - 1.8), (wide - 0.8, TOP - 1.8), width=1.0)
    for k, (pair, treatment, outcome) in enumerate(ROWS):
        y = TOP - 1.8 - (k + 0.5) * ROW
        say(c, PAIR, y, pair, color="muted")
        say(c, TREATMENT, y, treatment, pos="right")
        say(c, OUTCOME, y, outcome, pos="right")
        if pair == "6":
            box(c, 0.2, y - 1.7, wide - 0.2, y + 1.7, color="accent", width=1.3)
        elif k < len(ROWS) - 2:
            c.segment((0.8, y - ROW / 2), (wide - 0.8, y - ROW / 2), color="muted", width=0.6)
    say(c, wide / 2, 2.6, "one place, one diet, one stretch of time", "for all twelve men", color="muted")
