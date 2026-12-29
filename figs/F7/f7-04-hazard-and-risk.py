"""F7, Chapter 4, fig:f7-04-hazard-and-risk. One bottle in two places."""

from _f7_04 import CODE, GLASS, WOOD, bottle, box, card, inch, person, say  # noqa: F401
from bhb.figlib import figure


def padlock(c, x, y):
    c.arc((x, y + 0.02), 0.065, 0, 180, color="ink", width=1.8)
    c.rounded_rect(x - 0.1, y - 0.15, x + 0.1, y + 0.03, 0.02, fill="#F2B33D", color="ink", width=0.9)
    c.circle((x, y - 0.055), 0.022, fill="ink", color="ink", width=0.3)


@figure(
    "f7-04-hazard-and-risk",
    size=(5.29, 3.5),
    alt=(
        "Two pictures of the same bottle with a drop on its label. On the left the bottle stands closed in a cupboard "
        "with a padlock, and an adult stands beside it. On the right it stands open on a kitchen table beside a glass, "
        "and a small child reaches up to the edge of the table. Below each picture lies a bar for the hazard and a bar "
        "for the risk. The two hazard bars are equally long. The risk bar is short on the left and long on the right."
    ))
def hazard_and_risk(c):
    inch(c)
    for x0 in (0, 2.72):
        card(c, x0, 0.88, x0 + 2.55, 3.4)
        c.segment((x0 + 0.1, 1.0), (x0 + 2.45, 1.0), color="ink", width=1.0)
    # the cupboard: an open view through its glass door
    box(c, 1.12, 1.0, 2.26, 2.72, fill=WOOD, width=1.1)
    box(c, 1.22, 1.1, 2.16, 2.62, fill=GLASS, width=0.9)
    c.segment((1.22, 2.08), (2.16, 2.08), color="ink", width=1.4)
    bottle(c, 1.62, 1.1, 1.0)
    padlock(c, 2.21, 1.92)
    person(c, (0.58, 1.0), 1.85, arm=-72)
    # the table
    x = 2.72
    box(c, x + 1.02, 1.82, x + 2.4, 1.92, fill=WOOD, width=1.0)
    for u in (1.14, 2.2):
        box(c, x + u, 1.0, x + u + 0.08, 1.82, fill=WOOD, width=1.0)
    bottle(c, x + 1.42, 1.92, 1.0, cap=False)
    box(c, x + 1.24, 1.92, x + 1.19, 1.92, width=0.2)
    c.polyline([(x + 1.88, 1.92), (x + 2.12, 1.92), (x + 2.16, 2.32), (x + 1.84, 2.32)], closed=True, fill="white", color="ink", width=1.0)
    c.polyline([(x + 1.89, 1.935), (x + 2.11, 1.935), (x + 2.14, 2.2), (x + 1.86, 2.2)], closed=True, fill="#F4EFE3", color="#F4EFE3", width=0.2)
    c.rounded_rect(x + 1.62, 1.92, x + 1.78, 2.0, 0.02, fill="ink", color="ink", width=0.5)
    person(c, (x + 0.62, 1.0), 1.0, arm=38)
    # the bars
    for x0, risk in ((0, 0.22), (2.72, 1.45)):
        say(c, x0 + 0.02, 0.58, "hazard", pos="right", gap=0)
        say(c, x0 + 0.02, 0.2, "risk", pos="right", gap=0)
        box(c, x0 + 0.9, 0.48, x0 + 0.9 + 1.3, 0.68, fill="muted")
        box(c, x0 + 0.9, 0.1, x0 + 0.9 + risk, 0.3, fill="accent")
