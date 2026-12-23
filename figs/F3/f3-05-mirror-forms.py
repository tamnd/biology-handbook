"""F3, Chapter 5, fig:mirror-forms. Two enantiomers of a molecule with one stereocentre. They have the same four
groups, yet no turn in space lays one on the other. They are mirror images across the dashed line."""

from _f3_05 import hashed, w, wedge  # noqa: F401
from bhb.figlib import figure


def form(c, ox, flip):
    o = (ox, 0.1)
    ul, ur = (ox - 0.9, 0.95), (ox + 0.9, 0.95)
    wend = (ox - flip * 0.55, -1.0)      # wedge toward the reader
    hend = (ox + flip * 0.65, -0.85)     # hashed, away
    c.segment(o, ul, color="ink", width=1.3)
    c.segment(o, ur, color="ink", width=1.3)
    wedge(c, o, wend)
    hashed(c, o, hend)
    c.circle(o, 0.08, fill="accent", color="accent", width=0.8)
    c.label(o, r"\mathrm{C}", pos="center")
    c.label(ul, r"\mathrm{H}", pos="above left")
    c.label(ur, r"\mathrm{F}", pos="above right")
    wl = "below left" if flip > 0 else "below right"
    hl = "below right" if flip > 0 else "below left"
    c.label(wend, r"\mathrm{Cl}", pos=wl)
    c.label(hend, r"\mathrm{Br}", pos=hl)


@figure("f3-05-mirror-forms", size=(w(0.9), 2.8),
        alt="Two drawings of a carbon bonded to hydrogen, fluorine, chlorine and bromine, one on each side of a"
            " vertical dashed line marked mirror. The chlorine sits on a solid wedge toward the reader and the bromine"
            " on a hashed wedge going back. The right drawing is the mirror image of the left, so the wedge and the"
            " hashed bond swap sides. A red dot marks the stereocentre on each. A note reads no turn in space lays one"
            " on the other.")
def mirror_forms(c):
    form(c, -1.6, +1)
    form(c, 1.6, -1)
    c.segment((0, -1.2), (0, 1.3), color="muted", width=1.0, dash="dashed")
    c.text((0, 1.5), "mirror", pos="above")
    c.text((0, -1.75), "no turn in space lays one on the other", pos="below")
