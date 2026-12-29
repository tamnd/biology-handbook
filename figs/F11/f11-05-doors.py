"""F11, Chapter 5, fig:doors. Five countries at four doors: may a life insurer see a genetic result?"""

from _f11_05 import CODE, door, letter, mid, w  # noqa: F401
from bhb.figlib import figure, tint

DOORS = [("open", ("United States", "law of 2008", "says nothing on", "life insurance")),
         ("chain", ("United Kingdom", "code of 2018", "no, with", "one exception")),
         ("shut", ("Canada", "law of 2017", "Australia", "from 8 October 2026")),
         ("shut", ("Viet Nam", "since 1 January 2026", "only when you", "ask in writing"))]


@figure("f11-05-doors", size=(w(1), 2.6), aspect="equal",
        alt="Four doors with the words, may a life insurer see your genetic result. Door one stands wide "
            "open: United States, law of 2008, says nothing on life insurance. Door two is held by a chain "
            "with a small gap: United Kingdom, code of 2018, no, with one exception. Door three is shut: "
            "Canada, law of 2017; Australia, from 8 October 2026. Door four is shut, and a hand beside it "
            "holds a letter: Viet Nam, law since 1 January 2026, only when you ask in writing.")
def doors(c):
    mid(c, 2.65, 2.5, "may a life insurer see your genetic result?")
    c.segment((0.02, 1.02), (5.28, 1.02), color="muted", width=1.2)
    for k, (state, lines) in enumerate(DOORS):
        x = 0.66 + 1.325 * k
        door(c, x - (0.2 if k == 3 else 0), 1.02, wide=0.62, high=1.15, state=state)
        for i, line in enumerate(lines):
            mid(c, x, 0.74 - 0.18 * i, line)
    # a hand with a letter, beside the fourth door
    x, y = 5.03, 1.52
    c.path([(x + 0.02, y - 0.5), (x + 0.2, y - 0.5), (x + 0.16, y - 0.2), (x + 0.02, y - 0.2)], closed=True, color="ink",
           width=1.0, fill=tint("series1", 0.4))
    c.rounded_rect(x - 0.03, y - 0.22, x + 0.18, y + 0.02, 0.06, color="ink", width=1.0, fill="white")
    letter(c, x + 0.02, y + 0.06, wide=0.34, high=0.22)
    c.rounded_rect(x + 0.0, y - 0.09, x + 0.07, y + 0.04, 0.03, color="ink", width=0.9, fill="white")
