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


@figure("f2-01-carbon-isotopes", size=(w(0.9), 2.4),
        alt="Three carbon nuclei in a row. Each has the same six red protons marked with a plus. The first,"
            " carbon-12, has six grey neutrons. The second, carbon-13, has seven. The third, carbon-14, has eight."
            " Below each is its name and its share of natural carbon: carbon-12 about 98.9 percent, carbon-13 about"
            " 1.1 percent, carbon-14 a trace. An electron cloud, the same for all three, is drawn faintly around"
            " each.")
def carbon_isotopes(c):
    for i, (name, neutrons, share) in enumerate(ISO):
        x = i * DX
        cloud(c, x, 0, 2.0, seed=10 + i, dots=420, size=0.075)
        nucleus(c, x, 0, 6, neutrons, r=0.2)
        c.text((x, -2.4), name, pos="center", size="footnotesize")
        c.text((x, -2.9), share, pos="center", size="footnotesize")
