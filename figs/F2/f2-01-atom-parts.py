"""F2, Chapter 1, fig:atom-parts. One atom: a stippled electron cloud, a nucleus drawn far too large, and a key.

The nucleus is drawn far larger than to scale; the real nucleus is about a hundred thousand times smaller than the
whole atom. The electrons are a haze of negative charge, not tracks.
"""

from _f2_01 import CODE, cloud, nucleus, proton_legend, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure

R = 4.0                                 # the radius of the drawn electron cloud


@figure("f2-01-atom-parts", size=(w(0.75), 3.0),
        alt="A single atom drawn as a faint, fuzzy ball of electron cloud, darkest near the middle and fading to"
            " nothing at the edge. At the very centre is a small dense knot, the nucleus, drawn far too large to be"
            " to scale, holding a few red protons marked with a plus and plain grey neutrons. A label points to the"
            " cloud and reads electrons, a smear of negative charge, not tracks. A scale note says the real nucleus"
            " is about one hundred thousand times smaller than the whole atom. No electron is drawn as a dot on a"
            " ring.")
def atom_parts(c):
    cloud(c, 0, 0, R, seed=1, dots=900, size=0.09)
    nucleus(c, 0, 0, 4, 4, r=0.34)
    c.arrow((R + 0.2, 1.3), (1.15, 0.35), width=0.8)
    lines(c, (R + 0.3, 1.3), r"nucleus:\\protons and\\neutrons", pos="right", align="left")
    c.arrow((R + 0.2, -1.6), (1.75, -1.0), width=0.8)
    lines(c, (R + 0.3, -1.6), r"electrons:\\a smear of\\charge,\\not tracks", pos="right", align="left")
    c.text((1.5, -R - 0.3), "the real nucleus is about 100000 times smaller than the atom", pos="below")
    proton_legend(c, R + 0.6, R - 0.3)
