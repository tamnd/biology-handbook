"""F2, Chapter 14, fig:summary. The chapter in one picture: proton handover, the pH scale, strong against weak."""

from _f2_14 import CODE, acid_colour, beaker, hop, ion, proton, w, whole
from _f2_kit import panels
from bhb.figlib import figure, tint


def transfer(c):
    for x, fill, word in ((-0.45, tint("water", 0.4), "acid"), (0.45, tint("energy", 0.4), "base")):
        c.circle((x, -0.1), 0.18, fill=fill, width=0.9)
        c.text((x, -0.32), word, pos="below")
    hop(c, (-0.38, 0.1), (0.36, 0.1), high=0.2)
    proton(c, 0, 0.45)


def scale(c):
    for i in range(28):
        a = -0.63 + 0.045 * i
        c.polygon([(a, -0.08), (a + 0.047, -0.08), (a + 0.047, 0.08), (a, 0.08)], fill=acid_colour(i / 2 + 0.25), color=None)
    c.polygon([(-0.63, -0.08), (0.63, -0.08), (0.63, 0.08), (-0.63, 0.08)], width=1.0)
    for i in range(15):
        c.tick((-0.63 + 0.09 * i, -0.08), (0, 1), length=2.4)
    for ph in (0, 7, 14):
        c.text((-0.63 + 0.09 * ph, -0.12), str(ph), pos="below")
    c.path([(-0.27, 0.12), (-0.27, 0.2), (-0.18, 0.2), (-0.18, 0.12)], color="accent", width=1.2)
    c.text((-0.2, 0.22), "one unit", pos="above", color="accent")


def beakers(c):
    for x, word in ((-0.38, "strong"), (0.38, "weak")):
        beaker(c, x, -0.32, 0.62, 0.8)
        c.text((x, -0.36), word, pos="below")
    for i, (a, b) in enumerate(((-0.56, -0.2), (-0.36, -0.12), (-0.18, -0.22), (-0.56, 0.05), (-0.3, 0.12), (-0.5, 0.25), (-0.18, 0.0),
                                (-0.16, 0.26))):
        ion(c, a, b, 1 if i % 2 else -1, r=0.048)
    for a, b in ((0.24, -0.2), (0.52, -0.16), (0.3, 0.02)):
        whole(c, a, b, r=0.048)
    ion(c, 0.56, 0.08, 1, r=0.048)
    ion(c, 0.4, 0.24, -1, r=0.048)


@figure("f2-14-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, a proton changing hands, shows one molecule passing a small circle marked H"
            " plus to another, with the giver labelled acid and the taker labelled base. The middle panel, the pH"
            " scale, shows a short ruler from 0 to 14 with a bracket spanning one unit labelled ten times the hydrogen"
            " ions. The right panel, strong against weak, shows two beakers at the same level, one full of separated"
            " ions and one full of whole molecules with a few ions.")
def summary(c):
    panels(c, [(r"a proton\\changing hands", transfer, r"acid to base"), (r"the pH scale", scale, r"ten times the\\hydrogen ions"),
               (r"strong\\against weak", beakers, r"how far\\it splits")], pitch=1.67, high=2.2, middle=-0.03)
