"""G1, Chapter 6, fig:neurospora. The arginine pathway of the bread mould and the growth table that reads it. A

precursor is turned to ornithine, then to citrulline, then to arginine, each step run by its own gene. A mutant
blocked at a step grows only when it is fed a molecule at or past the block, so the table points to where each gene
acts [@srb1944].
"""

from _g1_06 import CODE, blob, w  # noqa: F401
from bhb.figlib import figure


def _tick(c, x, y, s=0.14):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color="ink", width=1.3)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color="ink", width=1.3)


def _cross(c, x, y, s=0.13):
    c.segment((x - s, y - s), (x + s, y + s), color="mutedtext", width=1.1)
    c.segment((x - s, y + s), (x + s, y - s), color="mutedtext", width=1.1)


@figure("g1-06-neurospora", size=(w(1), 3.5), aspect="equal",
        alt="A three-step pathway for building arginine, drawn left to right: a precursor, then an arrow run by gene"
            " one to ornithine, then an arrow run by gene two to citrulline, then an arrow run by gene three to"
            " arginine. Below the pathway, a table of three mutant classes against three supplements, ornithine,"
            " citrulline and arginine. The class blocked at step one grows, marked with a tick, on all three"
            " supplements. The class blocked at step two grows on citrulline and arginine but not ornithine. The class"
            " blocked at step three grows on arginine only. A note says each mutant is rescued by its own molecule and"
            " every one downstream.")
def neurospora(c):
    # the pathway across the top
    xs = [0.6, 2.4, 4.2, 6.0]
    y = 4.2
    names = [["precursor"], ["ornithine"], ["citrulline"], ["arginine"]]
    for x, nm in zip(xs, names):
        blob(c, x, y, r=0.2, fill="white", label=nm)
    for k in range(3):
        c.arrow((xs[k] + 0.26, y), (xs[k + 1] - 0.26, y), color="muted", width=1.0)
        xm = (xs[k] + xs[k + 1]) / 2
        c.text((xm, y + 0.22), "gene %d" % (k + 1), pos="above", size="footnotesize", color="mutedtext")

    # the growth table
    cols = ["ornithine", "citrulline", "arginine"]
    rows = ["blocked at 1", "blocked at 2", "blocked at 3"]
    grow = [[True, True, True], [False, True, True], [False, False, True]]
    cell, wide = 0.6, 0.95
    tx, ty = 1.9, 2.6
    for j, col in enumerate(cols):
        c.text((tx + (j + 0.5) * wide, ty + 0.18), col, pos="above", size="footnotesize", color="mutedtext")
    for i, rlab in enumerate(rows):
        c.text((tx - 0.15, ty - (i + 0.5) * cell), rlab, pos="left", size="footnotesize", color="mutedtext")
    for j in range(4):
        c.segment((tx + j * wide, ty), (tx + j * wide, ty - 3 * cell), color="light", width=0.8)
    for i in range(4):
        c.segment((tx, ty - i * cell), (tx + 3 * wide, ty - i * cell), color="light", width=0.8)
    for i in range(3):
        for j in range(3):
            cx, cy = tx + (j + 0.5) * wide, ty - (i + 0.5) * cell
            if grow[i][j]:
                _tick(c, cx, cy)
            else:
                _cross(c, cx, cy)

    c.text((3.3, 0.35), "each mutant is rescued by its own molecule and every one downstream", pos="center",
           size="footnotesize", color="mutedtext")
