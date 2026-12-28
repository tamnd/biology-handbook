"""A1, Chapter 3, fig:a1-03-yeast-distance (01-the-row-from-fish-to-human.md). Places of 103 at which cytochrome c of nine animals
differs from that of baker's yeast, counted from the chains in UniProt (refs/uniprotcytc.yaml)."""

from _a1_03 import line, say, w
from bhb.figlib import figure, tint

ROWS = [("compost worm", 38), ("fruit fly", 38), ("silk moth", 42), ("starfish", 40), ("dogfish", 42), ("tuna", 38), ("bullfrog", 40),
        ("chicken", 38), ("cat", 38)]
W, H = w(1), 2.95
X0, X1, Y0, DY = 1.42, 4.92, 0.52, 0.255


@figure("a1-03-yeast-distance", size=(W, H), aspect="equal",
        alt="A chart with nine rows and a scale from 0 to 50 differences from yeast. Compost worm 38, fruit fly 38, silk moth "
            "42, starfish 40, dogfish 42, tuna 38, bullfrog 40, chicken 38, cat 38. The dots stand almost in one upright "
            "line. The dots of the worm and the cat are filled in the accent colour and lie on the same value.")
def yeast_distance(c):
    c.view(0, W, 0, H)

    def at(v):
        return X0 + (X1 - X0) * v / 50
    top = Y0 + DY * 8 + 0.17
    c.segment((X0, Y0 - 0.17), (X1, Y0 - 0.17), color="ink", width=0.9)
    for v in range(0, 51, 10):
        c.segment((at(v), Y0 - 0.17), (at(v), Y0 - 0.22), color="ink", width=0.9)
        if v:
            c.segment((at(v), Y0 - 0.17), (at(v), top), color=tint("muted", 0.70), width=0.5)
        say(c, at(v), Y0 - 0.31, str(v))
    c.segment((X0, Y0 - 0.17), (X0, top), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.055, "places that differ from yeast, out of 103")
    c.segment((at(38), Y0), (at(38), Y0 + 8 * DY), color="accent", width=0.8, dash="dashed")
    for k, (n, v) in enumerate(ROWS):
        y, hot = Y0 + DY * k, n in ("compost worm", "cat")
        say(c, X0 - 0.10, y, n, pos="left", color="accent" if hot else "ink")
        line(c, (X0, y), (at(v) - 0.06, y), color=tint("muted", 0.55), width=0.7)
        c.circle((at(v), y), 0.062, fill="accent" if hot else "white", color="accent" if hot else "ink", width=1.5)
        say(c, at(v) + 0.10, y, str(v), pos="right", color="accent" if hot else "ink")
