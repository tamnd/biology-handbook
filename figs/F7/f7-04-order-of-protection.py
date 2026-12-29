"""F7, Chapter 4, fig:f7-04-order-of-protection. Four kinds of protection, from the source to the person."""

from _f7_04 import CODE, GLASS, PAPER, box, bust, clock, cross, drop, flame, inch, lines, say, tickmark  # noqa: F401
from bhb.figlib import BACK, figure, tint

STEP = 0.9


@figure(
    "f7-04-order-of-protection",
    size=(5.19, 3.6),
    alt=(
        "Four rows. Each row has a source of danger on the left and a person on the right. Row 1, replace: the source is "
        "crossed out and a harmless one stands in its place. Row 2, enclose: a closed box stands around the source. Row "
        "3, organise: between source and person hang a clock and a sign with a list. Row 4, protect the person: the "
        "person wears goggles and gloves, and the source is open. An arrow on the left leads down from 'first' to 'last'."
    ))
def order_of_protection(c):
    inch(c)
    say(c, 0.0, 0.62, "first")
    c.arrow((0.0, 0.46), (0.0, -3 * STEP + 0.14), color="accent", width=2.0)
    say(c, 0.0, -3 * STEP - 0.02, "last")
    for k, words in enumerate(("replace", "enclose", "organise", "protect|the person")):
        y = -k * STEP
        c.rounded_rect(0.34, y - 0.08, 5.1, y + 0.74, 0.05, fill=tint("muted", 0.93), color=tint("muted", 0.7), width=0.6, layer=BACK)
        lines(c, (0.46, y + 0.33), words, pos="right", align="left", gap=0)
        bust(c, 4.7, y, 0.92, goggles=k == 3, gloves=k == 3)
        if k == 0:
            flame(c, 1.98, y + 0.12)
            cross(c, 1.98, y + 0.32, 0.22)
            drop(c, 2.6, y + 0.13, 1.1)
        else:
            flame(c, 2.0, y + 0.12)
        if k == 1:
            c.rounded_rect(1.68, y + 0.04, 2.32, y + 0.66, 0.04, color="ink", width=2.4)
        if k == 2:
            clock(c, 2.86, y + 0.33, 0.24)
            box(c, 3.3, y + 0.04, 3.74, y + 0.62, fill=PAPER)
            for v in (0.49, 0.33, 0.17):
                tickmark(c, 3.41, y + v, 0.1)
                c.segment((3.5, y + v), (3.68, y + v), color="muted", width=1.1)
