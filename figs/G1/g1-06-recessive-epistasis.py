"""G1, Chapter 6, fig:recessive-epistasis. The Labrador coat. Gene E runs the step that lays down dark pigment, and

gene B then sets the shade to black or brown. When a dog is e e the dark-pigment step never runs, so the coat is
yellow whatever gene B carries. The dihybrid cross B b E e by B b E e splits nine black to three chocolate to four
yellow.
"""

from _g1_06 import BLACK, BROWN, CODE, YELLOW, blob, combine, square, w  # noqa: F401
from bhb.figlib import figure, tint

_GAMETES = ["BE", "Be", "bE", "be"]


@figure("g1-06-recessive-epistasis", size=(w(1), 3.4), aspect="equal",
        alt="On the left, a two-step pathway: gene E switches the dark-pigment step on, then gene B sets the shade to"
            " black or brown; a note says if e e, the switch is off and the coat is yellow. On the right, a four by"
            " four Punnett square for B b E e crossed with B b E e, the sixteen cells labelled with their genotypes."
            " Nine cells with B and E are filled black and marked black; three cells that are b b with E are filled"
            " brown and marked chocolate; the four cells that are e e are filled pale yellow and marked yellow. Below,"
            " the counts read nine black to three chocolate to four yellow.")
def recessive_epistasis(c):
    # left: the pathway, drawn top to bottom
    xp, ys = 0.95, [3.0, 1.9, 0.8]
    blob(c, xp, ys[0], r=0.26, fill="white")
    blob(c, xp, ys[1], r=0.26, fill=tint("ink", 0.35))
    blob(c, xp, ys[2], r=0.26, fill=BLACK)
    for y, words in zip(ys, (["start"], ["dark", "pigment"], ["black or", "brown"])):
        for k, line in enumerate(words):
            c.text((xp - 0.34, y + 0.11 * (len(words) - 1) - 0.22 * k), line, pos="left", size="footnotesize")
    for (y0, y1, over) in [(ys[0], ys[1], ("gene E:", "switch on")), (ys[1], ys[2], ("gene B:", "set shade"))]:
        c.arrow((xp, y0 - 0.3), (xp, y1 + 0.32), color="muted", width=1.0)
        ym = (y0 + y1) / 2
        c.text((xp + 0.25, ym + 0.12), over[0], pos="right", size="footnotesize", color="mutedtext")
        c.text((xp + 0.25, ym - 0.14), over[1], pos="right", size="footnotesize", color="mutedtext")
    c.text((xp, 0.3), "if $ee$: switch off, yellow", pos="center", size="footnotesize", color="mutedtext")

    # right: the square
    contents, fills = [], {}
    for i, side in enumerate(_GAMETES):
        row = []
        for j, top in enumerate(_GAMETES):
            g = combine(top, side)
            row.append(g)
            if "E" in g[2:]:
                fills[(i, j)] = BLACK if "B" in g[:2] else BROWN
            else:
                fills[(i, j)] = YELLOW
        contents.append(row)
    labels = [" ".join(gm) for gm in _GAMETES]
    square(c, x0=3.9, ytop=3.3, cell=0.58, top=labels, side=labels, contents=contents, fills=fills)
    c.text((5.1, 0.4), "9 black : 3 chocolate : 4 yellow", pos="center", size="footnotesize", color="mutedtext")
