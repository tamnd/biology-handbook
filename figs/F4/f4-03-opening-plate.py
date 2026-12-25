"""F4, Chapter 3, fig:opening-plate. Chance decides which pot gets the food. A coin is tossed for each pot of a

tray, so the fed and unfed pots fall in no pattern, and no unseen order across the tray lines up with the food.
"""

from _f4_03 import CODE, coin, mark, smallpot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A tray of twelve pots of seedlings, all alike, stands on a bench. A hand holds a coin above the tray. Above"
       " the hand a note reads heads, the pot gets the food, tails, the pot gets none. Six pots already carry a"
       " small spoon to mark that they were given the food, and six carry a crossed spoon to mark that they were"
       " not, and the fed and unfed pots sit in no pattern across the tray. A caption to the side reads chance"
       " decides each pot, so no order in the tray lines up with the food. The point of the picture is that the"
       " gardener does not choose which pot gets the food, the coin does, and that keeps any unseen difference"
       " across the tray from riding with the treatment.")

# which of the twelve pots get the food, in no pattern across the two rows
FED = {0, 2, 3, 5, 7, 9}


@figure("f4-03-opening-plate", size=(w(1.0), 3.0), aspect="equal", alt=ALT)
def opening_plate(c):
    c.segment((0.3, 0.55), (9.7, 0.55), color="mutedtext", width=1.0)      # the bench
    xs = [1.1 + 1.5 * k for k in range(6)]
    rows = [(1.3, range(0, 6)), (3.5, range(6, 12))]
    for cy, idx in rows:
        for col, i in enumerate(idx):
            cx = xs[col]
            smallpot(c, cx, cy)
            mark(c, cx + 0.55, cy + 0.2, crossed=(i not in FED))
    # the coin above the tray
    coin(c, 8.7, 6.4, r=0.5, face="H")
    c.segment((8.4, 5.9), (8.0, 5.2), color="ink", width=1.0)              # the tossing hand, a simple stroke
    c.segment((8.0, 5.2), (7.4, 5.4), color="ink", width=1.0)
    c.text((5.0, 7.2), "heads, the pot gets the food; tails, the pot gets none",
           pos="center", size="footnotesize")
    c.text((5.0, 5.6), "chance decides each pot, so no order in the tray lines up with the food",
           pos="center", size="footnotesize", color="mutedtext")
