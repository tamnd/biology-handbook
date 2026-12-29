"""F6, Chapter 7, fig:f6-07-missing-map. Where NA stands in six columns of the 344 rows."""

from _f6_07 import rows, say, w
from bhb.figlib import figure, tint

W, H = w(0.95), 3.4
COLUMNS = (("beak", "Culmen Length (mm)"), ("flipper", "Flipper Length (mm)"), ("mass", "Body Mass (g)"), ("sex", "Sex"),
           ("nitrogen", "Delta 15 N (o/oo)"), ("carbon", "Delta 13 C (o/oo)"))
TOP, LOW = 3.04, 0.42


def level(row):
    """The height on the page of a row of the table, from 1 to 344."""
    return TOP - (row - 0.5) * (TOP - LOW) / 344


@figure("f6-07-missing-map", size=(W, H), aspect="equal",
        alt="A map of 344 rows and six columns with a dark dash for each missing cell. Beak, flipper and mass "
            "have two dashes each, at the same two rows. Sex has 11, nitrogen 14 and carbon 13.")
def missing_map(c):
    c.view(0, W, 0, H)
    table = rows()
    counts = []
    for i, (name, key) in enumerate(COLUMNS):
        x = 0.74 + 0.715 * i
        holes = [n for n, r in enumerate(table, 1) if r[key] == "NA"]
        counts.append(len(holes))
        c.polygon([(x, LOW), (x + 0.62, LOW), (x + 0.62, TOP), (x, TOP)], fill=tint("ink", 0.92), color="light", width=0.6)
        for n in holes:
            c.segment((x, level(n)), (x + 0.62, level(n)), color="ink", width=1.3)
        say(c, x + 0.31, TOP + 0.16, name)
        say(c, x + 0.31, LOW - 0.17, r"\textbf{" + str(len(holes)) + "}")
    assert counts == [2, 2, 2, 11, 14, 13]
    for n in (1, 100, 200, 300, 344):
        c.segment((0.60, level(n)), (0.68, level(n)), color="ink", width=0.7)
        say(c, 0.56, level(n), str(n), pos="left")
    say(c, 0.68, TOP + 0.16, "row", pos="left")
    say(c, 0.68, LOW - 0.17, "NA", pos="left")
