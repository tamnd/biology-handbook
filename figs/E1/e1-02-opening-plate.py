"""E1, Chapter 2, fig:e1-02-opening-plate. The rock pigeon and four fancy breeds, drawn by hand, not to scale."""

from _e1_02 import CODE, fantail, pouter, rock_pigeon, tumbler, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-02-opening-plate", size=(w(1), 3.5), aspect="equal",
        alt="A drawing of five pigeons. At the top centre stands the wild rock pigeon, grey, with two dark bars on the"
            " wing. Lines run down from it to four fancy breeds in a row: the fantail with a wide upright fan of tail"
            " feathers, the pouter with a large round crop, the carrier with a long beak and a lump of bare skin at its"
            " base, and the short-faced tumbler, small and round with a tiny beak.")
def plate(c):
    c.view(0, 15.87, 0, 10.5)
    rock_pigeon(c, 8.1, 8.1, 1.75, fill=tint("ink", 0.72))
    c.text((11.4, 8.6), "the wild rock pigeon", pos="right", size="footnotesize")
    y = 5.15
    c.segment((2.1, y + 0.55), (14.1, y + 0.55), color="muted", width=1.0)
    c.segment((8.0, 6.55), (8.0, y + 0.55), color="muted", width=1.0)
    for x in (2.1, 6.1, 10.0, 14.1):
        c.arrow((x, y + 0.55), (x, y - 0.1), color="muted", width=1.0)
    fantail(c, 2.6, 2.2, 1.35)
    pouter(c, 6.1, 2.55, 1.35)
    rock_pigeon(c, 10.1, 2.2, 1.3, bars=False, carrier=True)
    tumbler(c, 14.3, 1.95, 1.35)
    for x, name in ((2.1, "fantail"), (6.1, "pouter"), (10.0, "carrier"), (14.2, "short-faced tumbler")):
        c.text((x, 0.55), name, pos="center", size="footnotesize")
