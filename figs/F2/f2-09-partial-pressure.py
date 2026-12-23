"""F2, Chapter 9, fig:partial-pressure. Two boxes of mixed gas, dark for nitrogen and light for oxygen in the same
four-to-one ratio, at sea level and on the summit. A bar under each breaks the total pressure into partial
pressures."""

from _f2_09 import CODE, scatter, w  # noqa: F401
from bhb.figlib import figure, tint

SCALE = 0.04   # units of bar length per kPa


def gas_box(c, x0, x1, n_total, seed, title, total_kpa):
    c.rounded_rect(x0, 2.2, x1, 5.4, 0.06, color="ink", width=1.0)
    pts = scatter((x0 + 0.25, 2.45, x1 - 0.25, 5.15), n_total, seed=seed)
    for i, (x, y) in enumerate(pts):
        c.point((x, y), color="accent" if i % 5 == 0 else "ink", r=1.5)
    c.text(((x0 + x1) / 2, 5.6), title, pos="above", size="footnotesize")
    # the bar: nitrogen then oxygen
    n2 = 0.79 * total_kpa * SCALE
    o2 = 0.21 * total_kpa * SCALE
    c.polygon([(x0, 1.0), (x0 + n2, 1.0), (x0 + n2, 1.4), (x0, 1.4)], fill=tint("ink", 0.6), color="ink", width=0.6)
    c.polygon([(x0 + n2, 1.0), (x0 + n2 + o2, 1.0), (x0 + n2 + o2, 1.4), (x0 + n2, 1.4)],
              fill=tint("accent", 0.4), color="accent", width=0.6)
    c.label((x0 + n2 / 2, 0.9), r"\mathrm{N_2}", pos="below", size="footnotesize", color="ink")
    c.label((x0 + n2 + o2 / 2, 1.5), r"\mathrm{O_2}", pos="above", size="footnotesize", color="accent")


@figure("f2-09-partial-pressure", size=(w(0.95), 2.9), aspect="auto",
        alt="Two boxes of gas side by side, each with dark nitrogen dots and light oxygen dots in a ratio of about"
            " four to one. The left box, sea level, is packed with dots; its bar shows a total of about 100"
            " kilopascals, 79 of nitrogen and 21 of oxygen. The right box, Everest summit, holds the same ratio but"
            " far fewer dots; its bar shows a total of about 34 kilopascals, 27 of nitrogen and 7 of oxygen.")
def partial_pressure(c):
    gas_box(c, 0.6, 5.0, 40, 5, "sea level, 100 kPa", 100.0)
    gas_box(c, 7.2, 10.4, 14, 9, "Everest, 34 kPa", 34.0)
    c.text((6.0, 0.2), "same share of oxygen, far smaller partial pressure", pos="below",
           size="footnotesize", color="mutedtext")
