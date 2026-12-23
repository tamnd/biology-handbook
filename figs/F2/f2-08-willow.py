"""F2, Chapter 8, fig:willow. Van Helmont's ledger: the tree gained about 74 kg while the soil lost only grams. At
one scale the loss of the soil is a sliver beside the gain of the tree."""

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

TRUNK = "#b9895a"


@figure("f2-08-willow", size=(w(0.85), 2.9),
        alt="A ledger of two balances. On the left, a young willow of 5 kilograms beside a pot of 200 kilograms of dry"
            " soil. On the right, after five years, the willow weighs about 79 kilograms and the soil weighs about"
            " 200 kilograms still. Below, two bars compare the change: the tree gained about 74 kilograms, drawn as a"
            " tall bar; the soil lost only a few tens of grams, drawn as a sliver next to it that is almost invisible"
            " at the same scale.")
def willow(c):
    # the ledger, two rows of round numbers
    rows = [("start", "willow 5 kg", "soil 200 kg"), ("after five years", "willow 79 kg", "soil 200 kg")]
    for i, (when, a, b) in enumerate(rows):
        y = 4.9 - i * 0.6
        c.text((-0.2, y), when, pos="left", size="footnotesize")
        c.text((3.0, y), a, pos="left", size="footnotesize")
        c.text((5.6, y), b, pos="left", size="footnotesize")
    c.segment((-0.2, 4.55), (8.2, 4.55), color="muted", width=0.5)

    # the two bars of change, at one scale (1 kg -> SCALE units)
    scale = 0.042
    base = 0.0
    bw = 1.1
    # the tree gained 74 kg
    gx = 2.2
    h = 74 * scale
    c.polygon([(gx, base), (gx + bw, base), (gx + bw, base + h), (gx, base + h)], fill=tint("plastid", 0.5),
              color="ink", width=1.0)
    c.text((gx + bw / 2, base + h + 0.2), "tree", pos="above", size="footnotesize")
    c.label((gx + bw / 2, base + h / 2), r"+74\ \mathrm{kg}", pos="center", size="footnotesize")
    # the soil lost about 0.06 kg: a sliver at the same scale
    sx = gx + bw + 1.4
    hs = max(0.06 * scale, 0.02)
    c.polygon([(sx, base), (sx + bw, base), (sx + bw, base + hs), (sx, base + hs)], fill=TRUNK,
              color="ink", width=1.0)
    c.text((sx + bw / 2, base - 0.22), "soil", pos="below", size="footnotesize")
    c.arrow((sx + bw + 1.2, 0.9), (sx + bw + 0.05, hs), color="muted", width=0.8)
    c.text((sx + bw + 1.35, 0.95), "lost only grams", pos="right", color="muted", size="footnotesize")
    c.segment((gx - 0.4, base), (sx + bw + 0.3, base), color="ink", width=1.0)
