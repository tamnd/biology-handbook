"""G1, Chapter 7, fig:fine-structure-map. A fine-structure map of one cistron (in the style of Benzer's maps, not his

exact figures). Each tick is a site where a mutation was found, placed by its recombination frequency with the
others. The sites lie in a line, because the frequencies add along it. Most sites were hit a few times; a small
number, the hotspots, were hit far more often than the rest.
"""

from _g1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure

Y = 2.2
SITES = [1.3, 1.8, 2.4, 3.0, 4.6, 5.1, 5.9, 6.4, 7.0, 7.6, 8.9, 9.5, 10.2, 10.7]
HOTSPOTS = [4.0, 8.3]
REPEATS = [2.4, 6.4, 9.5]


@figure("g1-07-fine-structure-map", size=(w(0.92), 2.5), aspect="auto",
        alt="A long horizontal line for one cistron, with many short vertical ticks along it marking the sites of"
            " mutations. The ticks are spaced unevenly. Most positions carry a tick of the same small height, but two"
            " positions carry tall bars rising well above the rest, labelled hotspots, to show that many independent"
            " mutations were found at those two places. Small stacked marks sit above a few ordinary sites to show a"
            " handful of repeats. A scale bar below the line is labelled recombination frequency, and a caption reads"
            " sites ordered along one cistron.")
def fine_structure_map(c):
    c.segment((1.0, Y), (11.0, Y), color="ink", width=1.2)
    for x in SITES:
        c.segment((x, Y), (x, Y + 0.3), color="muted", width=0.9)
    for x in REPEATS:
        for k in range(3):
            c.point((x, Y + 0.45 + 0.16 * k), color="mutedtext", r=1.2)
    for x in HOTSPOTS:
        c.segment((x, Y), (x, Y + 1.3), color="accent", width=1.6)
    c.text((6.15, 3.95), "hotspots", pos="center", size="footnotesize", color="accent")
    for x in HOTSPOTS:
        c.segment((6.15, 3.8), (x, Y + 1.35), color="light", width=0.7)

    c.segment((1.0, 1.35), (3.0, 1.35), color="ink", width=1.0)
    c.segment((1.0, 1.25), (1.0, 1.45), color="ink", width=0.9)
    c.segment((3.0, 1.25), (3.0, 1.45), color="ink", width=0.9)
    c.text((2.0, 1.0), "recombination frequency", pos="center", size="footnotesize", color="mutedtext")

    c.text((6.0, 0.4), "sites ordered along one cistron", pos="center", size="footnotesize")
