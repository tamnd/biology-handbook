"""F3, Chapter 5, fig:f3-05-medicines-chiral. The number of stereocentres in ten medicines."""

from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-05-medicines-chiral",
    size=(5.02, 3.0),
    alt="A horizontal bar chart of the number of stereocentres in ten medicines, counted from the standard"
    " structure. Morphine has five, penicillin G three, menthol three, thalidomide one, adrenaline one,"
    " naproxen one, ibuprofen one, and caffeine, aspirin and paracetamol zero each. The bars run from a"
    " baseline marked zero to five stereocentres.")
def medicines_chiral(c):
    inch(c)
    rows = (
        ("morphine", 5),
        ("penicillin G", 3),
        ("menthol", 3),
        ("thalidomide", 1),
        ("adrenaline", 1),
        ("naproxen", 1),
        ("ibuprofen", 1),
        ("caffeine", 0),
        ("aspirin", 0),
        ("paracetamol", 0),
    )
    k = 0.7
    for i, (name, n) in enumerate(rows):
        y = -0.23 * i
        c.text((-0.07, y), name, pos="left")
        if n:
            c.path(
                [(0, y - 0.075), (k * n, y - 0.075), (k * n, y + 0.075), (0, y + 0.075)],
                closed=True,
                color=None,
                fill=tint("dna", 0.25),
            )
        c.text((k * n + 0.06, y), str(n), pos="right", color="ink" if n else "muted")
    c.segment((0, 0.14), (0, -2.24), width=1.0)
    c.segment((0, -2.24), (5 * k, -2.24), width=1.0)
    for n in range(6):
        c.segment((k * n, -2.24), (k * n, -2.29), width=0.9)
        c.text((k * n, -2.31), str(n), pos="below")
    c.text((2.5 * k, -2.5), "number of stereocentres", pos="below")
