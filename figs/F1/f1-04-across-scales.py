"""F1, Chapter 4, fig:across-scales. The twenty numbers climb from the molecule to the planet, one group to a scale.
A number at a high scale is reached by multiplying the numbers at the scale below [milo2015, sender2016, baron2018].
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

# (x centre, bottom y, name, chips top to bottom)
STATIONS = [
    (1.4, 0.3, "molecule", [r"110\ \mathrm{Da}", r"2.5\ \mathrm{kJ/mol}", r"20\ \mathrm{nm}"]),
    (3.9, 0.7, "cell", [r"1\ \mu\mathrm{m}^3", r"3\times10^{6}", r"20\ \mathrm{min}"]),
    (6.5, 1.1, "body", [r"3\times10^{13}", r"100\ \mathrm{W}"]),
    (9.1, 1.5, "planet", [r"550\ \mathrm{Gt}"]),
]
CW, CH = 1.05, 2.4


@figure("f1-04-across-scales", size=(w(1), 3.6), aspect="auto",
        alt="Four stations along an arrow that climbs from left to right, one for each scale of life. The first, the"
            " molecule, lists an amino acid at 110 daltons, the thermal energy 2.5 kilojoules per mole, and a ribosome"
            " 20 nanometres across. The second, the cell, lists an Escherichia coli of one cubic micrometre, three"
            " million proteins, and a doubling time of twenty minutes. The third, the body, lists thirty trillion"
            " cells and a resting power of one hundred watts. The fourth, the planet, lists 550 gigatonnes of carbon"
            " in all life. Arrows between the stations are labelled multiply, to show that a number at one scale is"
            " reached by multiplying the numbers at the scale below.")
def across_scales(c):
    c.arrow((0.4, 0.5), (9.9, 3.5), color="muted", width=1.0)
    mids = []
    for cx, y0, name, chips in STATIONS:
        top = y0 + CH
        c.rounded_rect(cx - CW, y0, cx + CW, top, 0.2, color="muted", width=0.9, fill=tint("ink", 0.98))
        c.text((cx, top - 0.3), name, pos="center", size="footnotesize")
        for i, chip in enumerate(chips):
            c.label((cx, top - 0.75 - i * 0.5), chip, pos="center", size="footnotesize", color="ink")
        mids.append((cx, (y0 + top) / 2))
    for (x0, y0), (x1, y1) in zip(mids[:-1], mids[1:]):
        c.arrow((x0 + CW, y0), (x1 - CW, y1), color="accent", width=0.8)
        c.label(((x0 + CW + x1 - CW) / 2, (y0 + y1) / 2 + 0.28), r"\times", pos="center",
                size="footnotesize", color="accent")
