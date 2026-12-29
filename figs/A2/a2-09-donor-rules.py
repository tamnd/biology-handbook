"""A2, Chapter 9, fig:a2-09-donor-rules (section 6). Who can give red cells and who can give plasma in the ABO system."""

from _a2_09 import PLASMA, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
G = ["O", "A", "B", "AB"]
MARKS = {"O": set(), "A": {"A"}, "B": {"B"}, "AB": {"A", "B"}}


@figure("a2-09-donor-rules", size=(W, H), aspect="equal",
        alt="Two square tables with four rows for the giver and four columns for the receiver, in the order O, A, B, AB. In the left table, for red cells, giver O fits all "
            "four, giver A fits A and AB, giver B fits B and AB, giver AB fits only AB. In the right table, for plasma, giver O fits only O, giver A fits O and A, giver B "
            "fits O and B, giver AB fits all four. The right table is the left one with rows and columns exchanged.")
def rules(c):
    c.view(0, W, 0, H)
    s = 0.44
    for x0, name, fits, fill in ((0.80, "Red cells", lambda g, r: MARKS[g] <= MARKS[r], "energy"), (3.45, "Plasma", lambda g, r: MARKS[r] <= MARKS[g], tint("rna", 0.35))):
        head(c, x0 + 2 * s, 2.80, name)
        say(c, x0 + 2 * s, 2.52, "receiver")
        say(c, x0 - 0.78, 2.26, "giver", pos="right")
        for j, r in enumerate(G):
            head(c, x0 + (j + 0.5) * s, 2.26, r)
        for i, g in enumerate(G):
            y = 2.08 - (i + 0.5) * s
            head(c, x0 - 0.20, y, g)
            for j, r in enumerate(G):
                x = x0 + (j + 0.5) * s
                c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], fill="white", color="muted", width=0.7)
                if fits(g, r):
                    c.circle((x, y), 0.14, fill=fill, color="ink", width=0.8)
    c.circle((2.12, 0.12), 0.09, fill="white", color="ink", width=0.8)
    c.circle((2.12, 0.12), 0.09, fill=tint("ink", 0.35), color="ink", width=0.8)
    say(c, 2.28, 0.12, "the pair fits", pos="right")
