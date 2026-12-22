"""C1, Chapter 1, fig:wavelength-ladder. A ladder of lengths in powers of ten, from 1 mm down to 1 pm, with the

wavelength of light, the light-microscope limit, and the far shorter wave of an electron marked on it.
"""

from _c1_01 import CODE, ladder_y, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e-6, 1e3                      # the ends of the ladder, in micrometres (1 pm and 1 mm)
GREEN, LIMIT = 0.55, 0.2                # green light 550 nm, light limit 200 nm (text, abbe1873)
RIBO_LO, RIBO_HI = 0.02, 0.03          # a ribosome is 20 to 30 nm (milo2015)
MEMBRANE, ATOM, ELECTRON = 0.004, 2e-4, 4e-6   # 4 nm (mitra2004), 0.2 nm, 4 pm (text)
assert GREEN == 550 / 1000 and LIMIT == 200 / 1000 and MEMBRANE == 4 / 1000
assert ATOM == 0.2 / 1000 and ELECTRON == 4 / 1e6
assert LO <= ELECTRON and GREEN <= HI


def lab(um):
    for unit, k in (("mm", 1e3), ("µm", 1.0), ("nm", 1e-3), ("pm", 1e-6)):
        if um >= k * (1 - 1e-9):
            return f"{um / k:g} {unit}"
    return f"{um / 1e-6:g} pm"


@figure("c1-01-wavelength-ladder", size=(w(0.9), 3.6), aspect="auto",
        alt="A vertical ladder of lengths in powers of ten from 1 millimetre at the top to 1 picometre at the bottom."
            " Marked on it: green light at 550 nanometres, the light-microscope limit at 200 nanometres, a ribosome at"
            " 20 to 30 nanometres, a membrane at about 4 nanometres, the spacing of atoms at about 0.2 nanometres, and"
            " the wave of a 100 kilovolt electron at about 4 picometres. An accent bracket joins the electron wave to"
            " the atom spacing, showing the electron wave reaches below the size of atoms.")
def wavelength_ladder(c):
    y0, y1, spine = 6, 96, 24

    def Y(um):
        return ladder_y(um, LO, HI, y0, y1)

    c.segment((spine, y0), (spine, y1), color="ink", width=1.2)
    decade = 1e3
    while decade >= LO * (1 - 1e-9):
        y = Y(decade)
        c.tick((spine, y), (-1, 0), length=3.0)
        c.text((spine - 2.5, y), lab(decade), pos="left", size="footnotesize", color="mutedtext")
        decade /= 10

    def mark(um, words):
        y = Y(um)
        c.point((spine, y), color="ink", r=1.8)
        c.segment((spine, y), (spine + 10, y), color="muted", width=0.5)
        c.text((spine + 12, y), words, pos="right", size="footnotesize")

    mark(GREEN, "green light, 550 nm")
    mark(LIMIT, "light-microscope limit, 200 nm")
    # the ribosome is a short band, 20 to 30 nm
    yb, yt = Y(RIBO_LO), Y(RIBO_HI)
    ym = (yb + yt) / 2
    c.segment((spine, yb), (spine, yt), color="ink", width=2.4)
    c.segment((spine, ym), (spine + 10, ym), color="muted", width=0.5)
    c.text((spine + 12, ym), "ribosome, 20 to 30 nm", pos="right", size="footnotesize")
    mark(MEMBRANE, "membrane, about 4 nm")
    mark(ATOM, "atoms, about 0.2 nm")
    mark(ELECTRON, "electron wave, about 4 pm")
    # the accent bracket joins the electron wave to the atom spacing
    xb = spine + 52
    ya, ye = Y(ATOM), Y(ELECTRON)
    c.brace((xb, ye), (xb, ya), color="accent", amplitude=4.0)
    c.text((xb + 6, (ya + ye) / 2 + 3), "the electron wave", pos="right", size="footnotesize", color="accent")
    c.text((xb + 6, (ya + ye) / 2 - 3), "reaches below atoms", pos="right", size="footnotesize", color="accent")
