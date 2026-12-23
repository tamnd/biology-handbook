"""G1, Chapter 12, fig:polyploidy. Two kinds of polyploid and the rule of even and odd sets. An autopolyploid gains
extra sets from one species; an allopolyploid joins sets from two species through a hybrid that then doubles. Bread
wheat has six sets that pair in twos and is fertile; the banana has three sets, one of each kind left without a
partner, so it is sterile and seedless.
"""

from _g1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)


def vbar(c, x, y, h=0.5, fill=DARK, hw=0.06):
    c.rounded_rect(x - hw, y - h / 2, x + hw, y + h / 2, hw, color="ink", width=0.8, fill=fill)


def wheat(c, x, y):
    """A simple wheat ear: a stalk with grains along it."""
    c.segment((x, y - 0.5), (x, y + 0.55), color="ink", width=1.0)
    for k in range(5):
        yy = y + 0.45 - 0.2 * k
        c.spline([(x, yy), (x + 0.16, yy + 0.1), (x + 0.22, yy), (x + 0.16, yy - 0.1), (x, yy)],
                 color="ink", width=0.8, closed=True, fill=tint("accent", 0.35))
        c.spline([(x, yy), (x - 0.16, yy + 0.1), (x - 0.22, yy), (x - 0.16, yy - 0.1), (x, yy)],
                 color="ink", width=0.8, closed=True, fill=tint("accent", 0.35))


def banana(c, x, y):
    """A simple banana: a crescent."""
    c.spline([(x - 0.4, y + 0.18), (x - 0.1, y - 0.22), (x + 0.35, y - 0.28),
              (x + 0.42, y - 0.06), (x + 0.05, y + 0.02), (x - 0.25, y + 0.3), (x - 0.4, y + 0.18)],
             color="ink", width=1.0, closed=True, fill=tint("accent", 0.35))


@figure("g1-12-polyploidy", size=(w(1), 3.6), aspect="equal",
        alt="Three panels. The left panel, autopolyploid, shows one species drawn as four identical short bars"
            " grouped together, with the note four sets, all from one species. The middle panel, allopolyploid,"
            " shows two species as two bars of one shade and two bars of another shade, joined by a cross symbol and"
            " labelled sets from two species, doubled; below it a wheat ear is drawn with the note bread wheat, six"
            " sets, 42 chromosomes, fertile. The right panel, triploid, shows three bars of one kind with one bar"
            " left over without a partner, labelled odd set left unpaired; below it a banana is drawn with the note"
            " banana, three sets, 33 chromosomes, seedless. A line reads: even sets pair in twos and breed, an odd"
            " set is left over and cannot.")
def polyploidy(c):
    # --- autopolyploid
    c.text((1.3, 5.9), "autopolyploid", pos="above", size="footnotesize")
    for i, dx in enumerate((-0.33, -0.11, 0.11, 0.33)):
        vbar(c, 1.3 + dx, 5.1, fill=DARK)
    c.text((1.3, 4.5), "four sets, all from", pos="below", size="footnotesize", color="mutedtext")
    c.text((1.3, 4.18), "one species", pos="below", size="footnotesize", color="mutedtext")

    # --- allopolyploid
    c.text((4.7, 5.9), "allopolyploid", pos="above", size="footnotesize")
    vbar(c, 4.3, 5.1, fill=DARK)
    vbar(c, 4.5, 5.1, fill=DARK)
    c.text((4.75, 5.1), "+", pos="center", size="footnotesize", color="mutedtext")
    vbar(c, 5.0, 5.1, fill=LITE)
    vbar(c, 5.2, 5.1, fill=LITE)
    c.text((4.7, 4.5), "sets from two", pos="below", size="footnotesize", color="mutedtext")
    c.text((4.7, 4.18), "species, doubled", pos="below", size="footnotesize", color="mutedtext")
    wheat(c, 4.7, 2.8)
    c.text((4.7, 1.9), "bread wheat: six sets,", pos="below", size="footnotesize")
    c.text((4.7, 1.58), "42 chromosomes, fertile", pos="below", size="footnotesize")

    # --- triploid
    c.text((8.3, 5.9), "triploid", pos="above", size="footnotesize")
    vbar(c, 8.1, 5.1, fill=DARK)
    vbar(c, 8.3, 5.1, fill=DARK)
    vbar(c, 8.65, 5.1, fill=DARK)
    c.text((8.65, 5.55), "odd", pos="above", size="footnotesize", color="accent")
    c.text((8.3, 4.5), "one set left", pos="below", size="footnotesize", color="mutedtext")
    c.text((8.3, 4.18), "unpaired", pos="below", size="footnotesize", color="mutedtext")
    banana(c, 8.3, 2.8)
    c.text((8.3, 1.9), "banana: three sets,", pos="below", size="footnotesize")
    c.text((8.3, 1.58), "33 chromosomes, seedless", pos="below", size="footnotesize")

    c.segment((3.0, 1.4), (3.0, 6.0), color="light", width=0.8)
    c.segment((6.5, 1.4), (6.5, 6.0), color="light", width=0.8)
    c.text((4.8, 0.9), "even sets pair in twos and breed; an odd set is left over and cannot",
           pos="below", size="footnotesize", color="mutedtext")
