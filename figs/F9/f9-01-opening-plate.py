"""F9, Chapter 1, fig:f9-01-opening-plate. The edge of the sea ice off Barrow, cut open: a reconstruction after the account and
the photographs of Albert (2000), not to scale."""

from _f9_01 import CODE, WATER, bowhead, person, rect, w, waves, words  # noqa: F401
from bhb.figlib import figure

SEA = 4.9


@figure("f9-01-opening-plate", size=(w(1), 2.75), aspect="equal",
        alt="The edge of the sea ice in spring, cut open. On the left two small figures without features stand on a ridge"
            " of thick fixed ice and look to the right. In the middle lies open water, where a whale comes up. On the"
            " right, under the drifting ice, a second whale lifts a cracked dome of thin ice with the top of its head.")
def plate(c):
    c.view(0, 15.87, 0.75, 9.0)
    rect(c, 0, 0.8, 15.87, SEA, fill=WATER, color=WATER, width=0.1)
    waves(c, 4.75, 8.95, SEA, 8, h=0.06, color="ink", width=0.9)
    bowhead(c, 6.35, 4.12, 0.44, 8)
    # the fixed ice with its ridge of blocks
    ice = [(0, 3.65), (1.2, 3.2), (2.4, 3.65), (3.6, 4.0), (4.75, 4.35), (4.75, 5.25), (3.9, 5.35), (3.5, 5.65),
           (2.9, 5.95), (1.7, 5.95), (1.1, 5.6), (0, 5.5)]
    c.polygon(ice, fill="white", width=1.1)
    for q in ([(0.95, 5.58), (1.75, 5.85), (1.5, 6.2), (0.9, 5.95)], [(2.75, 5.88), (3.55, 5.55), (3.7, 5.9), (3.05, 6.25)],
              [(3.75, 5.35), (4.35, 5.28), (4.3, 5.65), (3.85, 5.72)]):
        c.polygon(q, fill="white", width=0.9)
    person(c, 1.95, 5.95, 0.95)
    person(c, 2.65, 5.95, 0.95)
    # the drifting ice: two floes, and thin ice that a whale lifts
    dome = [(11.35, 4.92), (12.0, 5.16), (12.5, 5.5), (13.05, 5.62), (13.6, 5.4), (14.3, 4.92)]
    c.polygon([(x, y + 0.2) for x, y in dome] + dome[::-1], fill="white", width=0.9)
    bowhead(c, 11.85, 4.52, 0.44, 13)
    c.polygon([(8.95, 4.45), (9.9, 4.25), (11.2, 4.55), (11.35, 5.12), (10.3, 5.22), (8.95, 5.15)], fill="white", width=1.1)
    c.polygon([(14.45, 4.45), (15.87, 4.25), (15.87, 5.25), (14.3, 5.12)], fill="white", width=1.1)
    for (x, y), dx in zip(dome[1:5], (-0.16, -0.06, 0.05, 0.16)):
        c.segment((x, y), (x + dx, y + 0.42), color="ink", width=1.0)
    for x, lines in ((2.3, ["the observers", "on the fixed ice"]), (6.9, ["the lead:", "open water"]),
                     (12.85, ["a whale breathes", "in the drifting ice"])):
        words(c, x, 8.2, lines, 0.52)
    c.arrow((6.9, 7.45), (6.9, 5.45), color="muted", width=0.9)
    c.arrow((12.85, 7.45), (12.85, 6.25), color="muted", width=0.9)
