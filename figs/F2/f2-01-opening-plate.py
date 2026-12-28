"""F2, Chapter 1, fig:opening-plate. The mass of a 70 kg body, sorted into pure elements, as blocks of true area.

The area of each block is the mass of that element in kilograms, from the body composition of the open text
(flowers2019): O 45, C 13, H 7, N 2, and about 3 kg of everything else.
"""

from _f2_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = 10.0, 7.0                        # the whole body: area 70 = mass in kg
O = 45.0                                # oxygen, as a full-height block on the left

ELEMENTS = [                            # the right column, stacked from the top
    ("C", 13.0, "energy"),
    ("H", 7.0, "water"),
    ("N", 2.0, "dna"),
    ("other", 3.0, "muted"),
]


@figure("f2-01-opening-plate", size=(w(1), 2.95),
        alt="A large rectangle that stands for the whole mass of a person of 70 kilograms, cut into blocks whose"
            " areas are the mass of each element. One wide block on the left is oxygen, about 45 kilograms. A column"
            " on the right is split into stacked blocks: carbon, about 13 kilograms, at the top; hydrogen, about 7"
            " kilograms; nitrogen, about 2 kilograms; and a last thin block for all other elements together, about 3"
            " kilograms. Each block is labelled with the symbol of the element and its mass in kilograms.")
def opening_plate(c):
    wo = O / H                          # width of the oxygen block
    c.polygon([(0, 0), (wo, 0), (wo, H), (0, H)], fill=tint("plastid", 0.65), color="ink", width=1.0)
    c.text((wo / 2, H / 2 + 0.4), "O", pos="center")
    c.text((wo / 2, H / 2 - 0.5), "oxygen, 45 kg", pos="center", size="footnotesize")

    wr = W - wo                         # width of the right column
    y = H
    for sym, mass, col in ELEMENTS:
        h = mass / wr
        y0 = y - h
        c.polygon([(wo, y0), (W, y0), (W, y), (wo, y)], fill=tint(col, 0.65), color="ink", width=1.0)
        mid = (wo + W) / 2
        if sym == "other":
            c.text((mid, (y0 + y) / 2), "other elements, 3 kg", pos="center", size="footnotesize")
        else:
            label = {"C": "carbon", "H": "hydrogen", "N": "nitrogen"}[sym]
            c.text((mid, (y0 + y) / 2), f"{sym}  {label}, {mass:.0f} kg", pos="center", size="footnotesize")
        y = y0
