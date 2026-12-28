"""F4, Chapter 3, fig:opening-plate. Chance decides which pot gets the food. A coin is tossed for each pot of a

tray, so the fed and unfed pots fall in no pattern, and no unseen order across the tray lines up with the food.
"""

from _f4_fair import coin, frame, pot, say, spoon, w
from bhb.figlib import figure

ALT = ("A tray of twelve pots of seedlings, all alike, stands on a bench. A hand tosses a coin above the tray. Beside"
       " the hand a note reads heads, the pot gets the food, tails, the pot gets none. Six pots already carry a small"
       " spoon to mark that they were given the food, and six carry a crossed spoon to mark that they were not, and"
       " the fed and unfed pots sit in no pattern across the tray. A caption to the side reads chance decides each"
       " pot, so no order in the tray lines up with the food. The point of the picture is that the gardener does not"
       " choose which pot gets the food, the coin does, and that keeps any unseen difference across the tray from"
       " riding with the treatment.")

SIZE = (w(1.0), 3.2)
FED = {0, 2, 3, 5, 7, 9}               # the pots that the coin gave the food, counted along the two rows


def open_hand(c, x, y):
    """A hand seen from the side with the palm up, which has tossed the coin over (x, y)."""
    palm = [(x + 8.2, y - 2.6), (x + 5.4, y - 1.9), (x + 3.4, y - 0.4), (x + 2.4, y + 0.5), (x + 1.9, y + 0.2),
            (x + 2.3, y - 0.9), (x + 0.6, y - 1.2), (x - 1.6, y - 0.9), (x - 3.4, y - 0.4), (x - 4.0, y - 0.8),
            (x - 3.2, y - 1.6), (x - 0.8, y - 2.5), (x + 1.8, y - 3.1), (x + 4.6, y - 4.2), (x + 8.2, y - 5.2)]
    c.spline(palm, width=1.1)
    c.segment((x + 8.2, y - 2.2), (x + 8.2, y - 5.6), width=1.1)


@figure("f4-03-opening-plate", size=SIZE, aspect="equal", alt=ALT)
def opening_plate(c):
    frame(c, *SIZE)
    say(c, 0.4, 28.6, "heads, the pot gets the food;", "tails, the pot gets none", pos="right")
    say(c, 0.4, 23.4, "chance decides each pot, so no order", "in the tray lines up with the food", pos="right",
        color="muted")
    coin(c, 42.0, 27.6, r=2.2, face="H")
    for dx in (-1.2, 0.0, 1.2):
        c.segment((42.0 + dx, 23.4), (42.0 + dx, 24.8 if dx else 25.0), color="muted", width=0.8)
    open_hand(c, 42.0, 22.4)

    for row, y in enumerate((10.4, 1.0)):
        c.segment((0.4, y), (51.2, y), color="muted", width=1.3)
        for k in range(6):
            x = 3.0 + 8.4 * k
            pot(c, x, y, h=3.4, half=1.7)
            spoon(c, x + 4.0, y + 2.9, food=6 * row + k in FED)
