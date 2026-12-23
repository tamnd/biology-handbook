"""F1, Chapter 5, fig:counting-bridge. The three stations of the counting bridge, grams, moles and molecules, joined
by arrows that run both ways. Divide by the molar mass to go from grams to moles; times Avogadro's number to go from
moles to molecules.
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

# (centre y, title, subtitle)
BANDS = [
    (6.4, "grams", "a mass on a balance"),
    (3.8, "moles", "an amount of substance"),
    (1.2, "molecules", "a count"),
]


@figure("f1-05-counting-bridge", size=(w(0.8), 3.2), aspect="auto",
        alt="A bridge with three rungs drawn as three stacked bands joined by arrows that point both ways. The top"
            " band is labelled grams, a mass you read off a balance. The middle band is labelled moles, the amount of"
            " substance. The bottom band is labelled molecules, the count. The arrow from grams to moles is labelled"
            " divide by the molar mass. The arrow from moles to molecules is labelled times Avogadro's number. The two"
            " arrows run both ways, so the bridge is crossed in either direction. The picture shows that a mass becomes"
            " a count, and a count becomes a mass, through the mole.")
def counting_bridge(c):
    xl, xr = 1.6, 6.4
    for cy, title, sub in BANDS:
        c.rounded_rect(xl, cy - 0.7, xr, cy + 0.7, 0.18, color="ink", width=1.1, fill=tint("accent", 0.92))
        c.text(((xl + xr) / 2, cy + 0.22), title, pos="center", size="normalsize")
        c.text(((xl + xr) / 2, cy - 0.32), sub, pos="center", size="footnotesize", color="mutedtext")
    xmid = (xl + xr) / 2
    # grams <-> moles
    c.arrow((xmid - 0.35, BANDS[0][0] - 0.7), (xmid - 0.35, BANDS[1][0] + 0.7), color="muted", width=0.9)
    c.arrow((xmid + 0.35, BANDS[1][0] + 0.7), (xmid + 0.35, BANDS[0][0] - 0.7), color="muted", width=0.9)
    c.text((xr + 0.2, (BANDS[0][0] + BANDS[1][0]) / 2), "divide by", pos="right", size="footnotesize", color="accent")
    c.text((xr + 0.2, (BANDS[0][0] + BANDS[1][0]) / 2 - 0.42), "the molar mass", pos="right",
           size="footnotesize", color="accent")
    # moles <-> molecules
    c.arrow((xmid - 0.35, BANDS[1][0] - 0.7), (xmid - 0.35, BANDS[2][0] + 0.7), color="muted", width=0.9)
    c.arrow((xmid + 0.35, BANDS[2][0] + 0.7), (xmid + 0.35, BANDS[1][0] - 0.7), color="muted", width=0.9)
    c.label((xr + 0.2, (BANDS[1][0] + BANDS[2][0]) / 2), r"\times\, N_A", pos="right",
            size="footnotesize", color="accent")
    c.text((xr + 0.2, (BANDS[1][0] + BANDS[2][0]) / 2 - 0.42), "Avogadro's number", pos="right",
           size="footnotesize", color="accent")
