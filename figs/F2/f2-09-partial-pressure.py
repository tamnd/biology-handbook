"""F2, Chapter 9, fig:partial-pressure. Two boxes of mixed gas, dark for nitrogen and light for oxygen in the same
four-to-one ratio, at sea level and on the summit. A bar under each breaks the total pressure into partial
pressures."""

from _f2_09 import CODE, air, w
from bhb.figlib import figure, tint

KPA = 0.021    # inches for 1 kPa on the bars
WIDE, HIGH = 2.25, 1.3


@figure("f2-09-partial-pressure", size=(w(0.95), 2.8),
        alt="Two boxes of gas side by side. Each holds two kinds of dot, dark for nitrogen and light for oxygen, in"
            " the same ratio of about four to one. The left box, marked sea level, is packed with dots and shows a"
            " total pressure of about 100 kilopascals, split into about 79 kilopascals of nitrogen and about 21"
            " kilopascals of oxygen. The right box, marked Everest summit, holds the same ratio of dots but far fewer"
            " of them, and shows a total pressure of about 34 kilopascals, split into about 27 kilopascals of"
            " nitrogen and about 7 kilopascals of oxygen. A bar under each box breaks the total pressure into the two"
            " partial pressures.")
def partial_pressure(c):
    for x, n, title, n2, o2 in ((0, 45, "sea level, 100 kPa", 79, 21), (2.65, 15, "Everest summit, 34 kPa", 27, 7)):
        c.rounded_rect(x, 0, x + WIDE, HIGH, 0.05, width=1.1)
        air(c, (x + 0.1, 0.1, x + WIDE - 0.1, HIGH - 0.1), n, seed=5, r=0.045)
        c.text((x + WIDE / 2, HIGH + 0.05), title, pos="above")
        a, b = x + n2 * KPA, x + (n2 + o2) * KPA
        c.polygon([(x, -0.4), (a, -0.4), (a, -0.18), (x, -0.18)], fill=tint("ink", 0.55), width=0.9)
        c.polygon([(a, -0.4), (b, -0.4), (b, -0.18), (a, -0.18)], fill=tint("accent", 0.6), width=0.9)
        c.text((x + (n2 * KPA / 2 if n2 > 50 else 0.28), -0.44), f"$\\mathrm{{N_2}}$: {n2} kPa", pos="below")
        c.text((x + (1.88 if n2 > 50 else 1.05), -0.44), f"$\\mathrm{{O_2}}$: {o2} kPa", pos="below", color="accent")
    c.text((2.45, -0.75), "same share of oxygen, far smaller partial pressure", pos="below")
