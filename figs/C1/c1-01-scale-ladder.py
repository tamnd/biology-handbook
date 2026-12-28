"""C1, Chapter 1, fig:scale-ladder. A tall ladder of lengths in powers of ten, from 1 metre to 0.1 nanometre, with

three bands beside it for the eye, the light microscope and the electron microscope, each reaching about a thousand
times deeper than the one before.
"""

from _c1_kit import lines
from _c1_01 import CODE, ladder_y, w  # noqa: F401
from bhb.figlib import figure, tint

LO, HI = 1e-4, 1e6                      # 0.1 nm and 1 m, in micrometres
LIMIT = 0.2                             # the light-microscope limit, 0.2 micrometres (abbe1873)
DECADES = [(1e6, "1 m"), (1e5, "10 cm"), (1e4, "1 cm"), (1e3, "1 mm"), (1e2, "0.1 mm"), (1e1, "10 µm"),
           (1.0, "1 µm"), (1e-1, "100 nm"), (1e-2, "10 nm"), (1e-3, "1 nm"), (1e-4, "0.1 nm")]
# (value in micrometres, band column, label): eye 42, light 52, electron 62
ITEMS = [(1200, 42, "frog egg, 1.2 mm"), (500, 42, "grain of sand, 0.5 mm"), (80, 42, "hair, 0.08 mm"),
         (300, 52, "onion cell, 300 µm"), (71, 52, "cheek cell, 71 µm"), (6, 52, "nucleus, 6 µm"),
         (2, 52, "bacterium, 2 µm"), (0.1, 62, "virus, 100 nm"), (0.025, 62, "ribosome, 25 nm"),
         (0.004, 62, "membrane, 4 nm"), (2e-4, 62, "atoms, 0.2 nm")]
assert LIMIT == 0.2 and 0.025 == 25 / 1000 and 0.004 == 4 / 1000


@figure("c1-01-scale-ladder", size=(w(1), 3.6), aspect="auto",
        alt="A tall ladder of lengths in powers of ten from 1 metre at the top to 0.1 nanometre at the bottom. Three"
            " bands run down beside it and overlap where they hand over. The eye band reaches from the top to about"
            " 0.1 millimetre, past a frog egg, a grain of sand and a hair. The light-microscope band reaches from"
            " about 0.1 millimetre to 0.2 micrometre, past an onion cell, a cheek cell, a nucleus and a bacterium. The"
            " electron-microscope band reaches from about 0.2 micrometre to 0.1 nanometre, past a virus, a ribosome, a"
            " membrane and the spacing of atoms. An accent line marks the light limit at 0.2 micrometres.")
def scale_ladder(c):
    y0, y1, spine = 5, 95, 34

    def Y(um):
        return ladder_y(um, LO, HI, y0, y1)

    # the three bands, each a little past its hand-over so the overlap shows
    for x, (hi, lo) in (((39, 45), (1e6, 6e1)), ((49, 55), (6e2, LIMIT)), ((59, 65), (4e-1, 1e-4))):
        yt, yb = Y(hi), Y(lo)
        c.rounded_rect(x[0], yb, x[1], yt, 2.5, color="muted", width=0.8, fill=tint("ink", 0.9))
    # the band names, each in a clear space by its band
    c.text((42, 97), "the eye", pos="above", size="footnotesize", color="mutedtext")
    c.text((44, 30), "light microscope", pos="center", size="footnotesize", color="mutedtext")
    c.text((48.5, 15), "electron microscope", pos="center", size="footnotesize", color="mutedtext")

    # the ladder spine with a tick and a label at each power of ten
    c.segment((spine, y0), (spine, y1), color="ink", width=1.2)
    for value, name in DECADES:
        y = Y(value)
        c.tick((spine, y), (-1, 0), length=3.0)
        c.text((spine - 2.5, y), name, pos="left", size="footnotesize", color="mutedtext")

    # the items, each a dot at its true height with a leader to a de-collided label on the right
    ys = sorted({Y(v) for v, _, _ in ITEMS}, reverse=True)
    rows = [90 - i * (82 / (len(ITEMS) - 1)) for i in range(len(ITEMS))]
    anchor = {}
    for i, (v, bx, _) in enumerate(sorted(ITEMS, key=lambda t: -Y(t[0]))):
        anchor[(v, bx)] = rows[i]
    for v, bx, words in ITEMS:
        ty, ay = Y(v), anchor[(v, bx)]
        c.point((bx, ty), color="ink", r=1.5)
        c.polyline([(bx, ty), (69, ay), (71, ay)], color="muted", width=0.5)
        c.text((72, ay), words, pos="right", size="footnotesize")

    # the accent line: the light-microscope limit at 0.2 micrometres, where light hands over to the electron
    yl = Y(LIMIT)
    c.segment((spine, yl), (58, yl), color="accent", width=1.2, dash="dashed")
    lines(c, (spine + 0.4, yl + 0.5), "light limit,\\\\0.2 µm", pos="above right", align="left", color="accent")
