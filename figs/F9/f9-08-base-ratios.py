"""F9, Chapter 8, fig:f9-08-base-ratios. Molecules of each base for each molecule of cytosine. Thymus: the mean of the
three preparations of chargaff1949; yeast: vischer1949."""

from _f9_08 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure

GROUPS = [(["Old hypothesis"], (1.0, 1.0, 1.0, 1.0)), (["Cattle thymus"], (1.6, 1.5, 1.3, 1.0)),
          (["Yeast"], (1.8, 1.9, 1.0, 1.0))]
UNIT = 2.5


@figure("f9-08-base-ratios", size=(w(1), 2.55), aspect="equal",
        alt="A bar chart with three groups of four bars for adenine, thymine, guanine and cytosine. The tetranucleotide"
            " bars all stand at 1.0. The bars of cattle thymus and of yeast do not, and their adenine and thymine, in red,"
            " are highest.")
def base_ratios(c):
    c.view(0, 15.87, 0, 7.65)
    base, left = 1.45, 1.3
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        yy = base + UNIT * v
        for a, b in ((left, 11.8), (12.95, 15.4)) if v == 2.0 else ((left, 15.4),):  # a gap for the number 1.9
            c.segment((a, yy), (b, yy), color="light" if v else "ink", width=0.7 if v else 1.1)
        c.text((left - 0.15, yy), f"{v:g}", pos="left", size="footnotesize", color="ink")
    c.segment((left, base), (left, base + UNIT * 2.05), color="ink", width=1.1)
    c.text((left - 0.6, 7.2), "\\strut Molecules for each cytosine", pos="right", size="footnotesize", color="ink")
    for g, (name, vals) in enumerate(GROUPS):
        x0 = 2.2 + 4.55 * g
        for k, (v, letter) in enumerate(zip(vals, "ATGC")):
            x = x0 + 0.95 * k
            rect(c, x - 0.36, base, x + 0.36, base + UNIT * v, fill="accent" if k < 2 else "muted", color="ink", width=0.8)
            c.text((x, base + UNIT * v + 0.28), f"{v:.1f}", pos="center", size="footnotesize", color="ink")
            c.text((x, base - 0.33), letter, pos="center", size="footnotesize", color="ink")
        words(c, x0 + 1.42, 0.4, name, color="ink")
