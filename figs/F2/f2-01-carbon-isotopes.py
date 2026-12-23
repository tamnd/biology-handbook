"""F2, Chapter 1, fig:carbon-isotopes. The three isotopes of carbon: same six protons, different neutron counts.

Shares of natural carbon from the open text (flowers2019): carbon-12 about 98.9 percent, carbon-13 about 1.1
percent, carbon-14 a trace.
"""

from _f2_01 import CODE, cloud, nucleus, w  # noqa: F401
from bhb.figlib import figure

ISO = [
    ("carbon-12", 6, "98.9\\%"),
    ("carbon-13", 7, "1.1\\%"),
    ("carbon-14", 8, "a trace"),
]
DX = 4.4


@figure("f2-01-carbon-isotopes", size=(w(0.9), 2.5),
        alt="Three carbon atoms in a row. Each has the same six red protons; the grey neutrons rise from six in"
            " carbon-12 to seven in carbon-13 to eight in carbon-14. A faint electron cloud, the same for all three,"
            " surrounds each. Below each is its name and its share of natural carbon: carbon-12 about 98.9 percent,"
            " carbon-13 about 1.1 percent, carbon-14 a trace.")
def carbon_isotopes(c):
    for i, (name, neutrons, share) in enumerate(ISO):
        x = i * DX
        cloud(c, x, 0, 1.9, seed=10 + i, dots=120, size=0.55)
        nucleus(c, x, 0, 6, neutrons, r=0.28)
        c.text((x, -2.4), name, pos="center", size="footnotesize")
        c.text((x, -2.85), share, pos="center", size="footnotesize")
