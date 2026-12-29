"""L1, Chapter 12, fig:l1-12-two-fields. Two fields beside Monks Wood: the share of the ground under trees and the share
of oaks [@broughton2021]."""

from _l1_12 import CODE, frame, rect, w  # noqa: F401
from bhb.figlib import figure, tint

YOUNG, OLD, WOOD = tint("plastid", 0.70), tint("plastid", 0.35), tint("ink", 0.45)
COVER = [(0, YOUNG, ["young field", "23 years"]), (57, OLD, ["old field", "39 years"]), (91, OLD, ["old field", "53 years"]), (96, WOOD, ["Monks", "Wood"])]
OAKS = [(48, YOUNG, ["young field"]), (59, OLD, ["old field"]), (10, WOOD, ["Monks", "Wood"])]


def bars(c, items):
    n = len(items)
    c.view(-0.35, n + 0.05, -34, 116)
    frame(c, (0, n), (0, 100), yname="percent", yticks=(0, 50, 100), over=(0, 0.05))
    for k, (v, fill, name) in enumerate(items):
        rect(c, k + 0.2, 0, k + 0.8, max(v, 0.8), fill=fill, color="ink", width=0.8)
        c.text((k + 0.5, v + 1), f"\\strut {v}", pos="above", gap=1)
        for j, one in enumerate(name):
            c.text((k + 0.5, -11 - 12.5 * j), "\\strut " + one, pos="center", color="mutedtext")


@figure("l1-12-two-fields", size=(w(1), 2.5), panels=2, cols=2, aspect="auto", ratios=(4, 3.1),
        alt="Two bar charts with four and three bars. Panel a, the share of the ground under trees at least 8 metres high: young field after 23 years 0 percent, old field after 39 years 57"
            " percent, old field after 53 years 91 percent, Monks Wood 96 percent. Panel b, the share of oaks among the trees with trunks at least 10 centimetres thick: young field 48"
            " percent, old field 59 percent, Monks Wood 10 percent.")
def two_fields(a, b):
    bars(a, COVER)
    a.caption = "ground under trees"
    bars(b, OAKS)
    b.caption = "oaks among the trees"
