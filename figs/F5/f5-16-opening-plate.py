"""F5, Chapter 16, fig:f5-16-opening-plate (index.md). The 455 models of Tiwari and co-workers [tiwari2021], one mark for
each, in the order of how the attempt ended."""

from _f5_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.85
COLS, ROWS, STEP = 35, 13, 0.151
KINDS = ((233, "ran as printed"), (40, "ran after a repair"), (13, "ran with help from the authors"), (169, "did not run"))


def mark(c, x, y, kind, r=0.052):
    if kind == 0:
        c.circle((x, y), r, color="ink", width=0.7, fill="ink", n=16)
    elif kind == 1:
        c.circle((x, y), r, color="ink", width=0.7, fill="white", n=16)
        c.polygon([(x + r * a, y + r * b) for a, b in ((0, 1), (-0.5, 0.866), (-0.866, 0.5), (-1, 0), (-0.866, -0.5), (-0.5, -0.866), (0, -1))],
                  color=None, fill="ink")
    elif kind == 2:
        c.circle((x, y), r, color="ink", width=0.7, fill="white", n=16)
        c.circle((x, y), r * 0.38, color=None, fill="ink", n=10)
    else:
        q = r * 0.85
        c.segment((x - q, y - q), (x + q, y + q), color="accent", width=1.1)
        c.segment((x - q, y + q), (x + q, y - q), color="accent", width=1.1)


@figure("f5-16-opening-plate", size=(W, H), aspect="equal",
        alt="455 small marks in 13 rows of 35, one for each published model that was tried. The first 233 are filled"
            " discs, named ran as printed. The next 40 are half-filled discs, named ran after a repair. The next 13 are"
            " rings with a dot, named ran with help from the authors. The last 169 are crosses, named did not run.")
def opening_plate(c):
    c.view(0, W, 0, H)
    many = [k for k, (n, _) in enumerate(KINDS) for _ in range(n)]
    assert len(many) == COLS * ROWS == 455
    for q, kind in enumerate(many):
        mark(c, 0.08 + STEP * (q % COLS), 2.75 - STEP * (q // COLS), kind)
    places = ((0.12, 0.45), (0.12, 0.18), (2.35, 0.45), (2.35, 0.18))
    for k, ((n, words), (x, y)) in enumerate(zip(KINDS, places, strict=True)):
        mark(c, x, y, k, r=0.06)
        c.text((x + 0.1, y), f"{n}~~{words}", pos="right")
