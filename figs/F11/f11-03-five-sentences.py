"""F11, Chapter 3, fig:five-sentences. Five harms and the sentences that answer them, in the order of the rules."""

from _f11_03 import CODE, box, harm, mid, w  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [(("prisoners used", "by force"), "1947", ("ask first",)),
        (("a medicine sold", "too early"), "1962", ("show that it is", "safe and works")),
        (("doctors who judge", "their own plan"), "1975", ("an independent", "committee")),
        (("the poor carry", "the risk"), "1979", ("choose people", "fairly")),
        (("results left", "in a drawer"), "2008", ("register, then", "publish"))]
STEP = 0.5


@figure("f11-03-five-sentences", size=(w(1), 2.95), aspect="equal",
        alt="Five rows, each with a dark circle for a harm, a line and a square for a rule with its year. Prisoners "
            "used by force: ask first, 1947. A medicine sold too early: show that it is safe and works, 1962. Doctors "
            "who judge their own plan: an independent committee, 1975. The poor carry the risk: choose people fairly, "
            "1979. Results left in a drawer: register, then publish, 2008.")
def five(c):
    top = 5 * STEP
    mid(c, 1.98, top + 0.2, "the harm", pos="left", color="muted")
    mid(c, 3.65, top + 0.2, "the sentence", pos="right", color="muted")
    for k, (left, year, right) in enumerate(ROWS):
        y = top - STEP * (k + 0.5) + 0.02
        if k % 2 == 0:
            c.rounded_rect(0.02, y - STEP / 2, 5.27, y + STEP / 2, 0.06, color=tint("ink", 0.93), width=0.3,
                           fill=tint("ink", 0.93))
        c.segment((2.2, y), (2.95, y), color="ink", width=1.4)
        harm(c, 2.2, y, 0.1)
        box(c, 2.95, y - 0.16, 3.47, y + 0.16, fill=tint("series5", 0.75), color="series5", width=1.6)
        mid(c, 3.21, y, year)
        mid(c, 1.98, y, left, pos="left")
        mid(c, 3.65, y, right, pos="right")
