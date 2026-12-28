"""F1, Chapter 6, fig:room-left. A square of cytoplasm, about a quarter full of macromolecules. Around one molecule a
dashed shell marks the excluded volume, the room closed to the centre of a new molecule: the
molecule itself plus the shell around it.
"""

from _f1_06 import CODE, blob, pack, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-06-room-left", size=(w(0.8), 2.7), aspect="equal",
        alt="A square drawn as a patch of cytoplasm, filled about a quarter full with rounded protein shapes,"
            " with water between them. Around one protein near the middle a dashed ring is drawn, larger than"
            " the protein, marking the excluded volume, the room closed to the centre of a new molecule: the"
            " protein itself plus the shell around it. A label reads about a quarter of the volume is full, and another points to the"
            " dashed ring and reads excluded volume.")
def room_left(c):
    # the unit of the canvas is one inch; the molecules fill a quarter of the square
    side = 2.3
    c.rounded_rect(0, 0, side, side, 0.05, color="ink", width=1.2, fill="white")
    x0, y0, r0 = 1.2, 1.15, 0.17
    # a free way for the pointer, from the dashed ring to the wall
    way = [(x0 + 0.05 * k, y0) for k in range(23)]
    molecules = pack(side, side, 21, (0.13, 0.17), 0.045, 11, [(x0, y0, 2 * r0)], [(way, 0.0)])
    for i, (x, y, r) in enumerate(molecules):
        blob(c, x, y, r, seed=i)
    # one molecule with its excluded shell
    blob(c, x0, y0, r0, seed=9.0, color="accent", width=1.2)
    c.circle((x0, y0), 2 * r0, color="accent", width=0.9, dash="dashed")
    c.segment((x0 + 2 * r0 + 0.02, y0), (side + 0.12, y0), color="muted", width=0.7)
    c.text((side + 0.17, y0), "\\strut excluded volume", pos="right", size="footnotesize", color="accent", gap=0)
    c.text((side / 2, -0.14), "\\strut about a quarter full", size="footnotesize")
