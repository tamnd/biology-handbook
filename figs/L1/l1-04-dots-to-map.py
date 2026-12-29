"""L1, Chapter 4, fig:l1-04-dots-to-map (06-from-dots-to-a-map.md). Four steps from records to a map of suitable climate, for the
made-up island of the text. The panels match mech:l1-04-envelope."""

from _l1_04 import CODE, ISLAND, SEEN, box, square_of, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
IN = [n for n, (t, r) in ISLAND.items() if 16 <= t <= 22 and 1800 <= r <= 2600]
SHADE = tint("accent", 0.6)


def island(c, shaded=""):
    for k, name in enumerate(ISLAND):
        x, y = square_of(k)
        box(c, x, x + 1, y, y + 1, fill=SHADE if name in shaded else "white", width=0.8)
        c.text((x + 0.29, y + 0.67), name, size="footnotesize")
        if name in SEEN:
            c.circle((x + 0.71, y + 0.29), 0.15, fill="ink", color=None)


def graph(c, others=False, edge=False):
    """The space of conditions: the panel is 4 wide and 3 high, for 10 to 24 deg C and 800 to 3,200 mm."""
    def at(t, r):
        return 0.35 + 3.5 * (t - 10) / 14, 0.1 + 2.75 * (r - 800) / 2400
    c.arrow((0.2, 0), (4.0, 0), color="ink", width=0.8)
    c.arrow((0.2, 0), (0.2, 3.0), color="ink", width=0.8)
    if edge:
        (x0, y0), (x1, y1) = at(16, 1800), at(22, 2600)
        box(c, x0, x1, y0, y1, fill=SHADE, edge="ink", width=1.1, dash="dashed")
    for name, (t, r) in ISLAND.items():
        p = at(t, r)
        if name in SEEN:
            c.circle(p, 0.12, fill="ink", color=None)
        elif others:
            c.circle(p, 0.11, fill="white", color="ink", width=0.9)
        if edge and name == "J":
            c.text((p[0] - 0.3, p[1] - 0.02), "J", size="footnotesize")
    words(c, 2.1, -0.4, "coldest month", color="mutedtext")
    words(c, 0.12, 3.3, "rain", pos="right", color="mutedtext")


@figure("l1-04-dots-to-map", size=(w(1), 1.75), panels=4, cols=4, aspect="equal",
        alt="Four panels. Panel a, records: an island of twelve squares in three rows of four, with dots in squares A, C, E"
            " and I. Panel b, climate at the dots: a graph with the coldest month and the rain as axes and four filled"
            " points. Panel c, a box: the same graph with a dashed box around the four points and eight hollow points for"
            " the other squares; one of them, J, lies in the box. Panel d, back to the map: the squares A, C, E, I and J"
            " are shaded, and J carries a question mark.")
def dots_to_map(a, b, c, d):
    assert IN == ["A", "C", "E", "I", "J"]
    for p in (a, b, c, d):
        p.view(-0.1, 4.15, -0.6, 3.55)
    island(a)
    a.caption = "records"
    graph(b)
    b.caption = "climate"
    graph(c, others=True, edge=True)
    c.caption = "a box"
    island(d, IN)
    x, y = square_of(list(ISLAND).index("J"))
    d.text((x + 0.74, y + 0.4), "?", size="footnotesize")
    d.caption = "the map"
