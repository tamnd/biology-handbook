"""F2, Chapter 1, fig:atom-parts. One atom: a stippled electron cloud, a nucleus drawn far too large, and a key.

The nucleus is drawn far larger than to scale; the real nucleus is about a hundred thousand times smaller than the
whole atom. The electrons are a haze of negative charge, not tracks.
"""

from _f2_01 import CODE, cloud, nucleus, proton_legend, w  # noqa: F401
from bhb.figlib import figure

R = 4.0                                 # the radius of the drawn electron cloud


@figure("f2-01-atom-parts", size=(w(0.75), 2.9),
        alt="A single atom as a faint fuzzy ball of electron cloud, darkest near the middle and fading to nothing"
            " at the edge. At the centre is a small dense knot, the nucleus, drawn far too large to be to scale,"
            " holding red protons and grey neutrons. A label points to the cloud and reads electrons, a smear of"
            " negative charge, not tracks. A note says the real nucleus is about one hundred thousand times smaller"
            " than the atom. A key names the proton and the neutron. No electron is drawn as a dot on a ring.")
def atom_parts(c):
    cloud(c, 0, 0, R, seed=1, dots=320, size=0.7)
    nucleus(c, 0, 0, 4, 4, r=0.34)
    c.arrow((2.2, 2.2), (0.6, 0.6), width=0.8)
    c.text((2.3, 2.35), "nucleus: protons and neutrons", pos="right", size="footnotesize")
    c.arrow((R * 0.75, -1.2), (R - 0.4, -0.2), width=0.8)
    c.text((R * 0.75, -1.45), "electrons: a smear of charge, not tracks", pos="below", size="footnotesize")
    c.text((0, -R - 0.5), "the real nucleus is about 100000 times smaller than the atom",
           pos="below", size="footnotesize")
    proton_legend(c, -R - 0.2, R - 0.3)
