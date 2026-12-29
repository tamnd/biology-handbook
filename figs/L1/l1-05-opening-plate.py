"""L1, Chapter 5, fig:l1-05-opening-plate. Thale cress and an oak, each with a scale bar of its own and with the time
from the seed to the first new seeds."""

from _l1_05 import CODE, acorns, cress, oak, say, scale_bar, w  # noqa: F401
from bhb.figlib import figure


@figure("l1-05-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="Two plants side by side, each with its own scale bar. On the left a thale cress with roots, a ring"
            " of leaves and a thin stem with long pods, with a bar of 5 centimetres and the words seed to seed:"
            " weeks. On the right a wide oak with a bar of 5 metres and the words seed to first acorns: decades."
            " Between them a leaf and two acorns of the oak with a bar of 2 centimetres.")
def opening_plate(c):
    c.view(0, 12.4, -2.05, 5.4)
    c.segment((0.2, 0), (3.9, 0), color="ink", width=1.0)
    cress(c, 1.75, 0.0, s=1.12)
    scale_bar(c, 3.05, 0.55, 1.12, "5 cm", pos="above")
    c.segment((6.4, 0), (12.3, 0), color="ink", width=1.0)
    oak(c, 9.35, 0, s=1.13)
    scale_bar(c, 11.1, 0.35, 1.05, "5 m", pos="above")
    acorns(c, 5.35, 2.6, s=0.95)
    scale_bar(c, 4.95, 2.1, 0.8, "2 cm")
    for x, a, b in ((1.95, "thale cress", "seed to seed: weeks"), (9.35, "oak", "seed to first acorns: decades")):
        say(c, x, -1.2, a)
        say(c, x, -1.7, b, color="mutedtext")
