"""F2, Chapter 7, fig:serial-dilution. A tenfold serial dilution: each step takes one part into nine parts of water.

Each tube holds one tenth of the concentration of the tube before it, so the colour of a dye fades by a factor of
ten at each step. After five steps the concentration is one ten-thousandth of the start. A colour that follows
concentration is the basis of the home colorimeter lab.
"""

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

STEPS = [
    ("stock", "$c$"),
    ("$1/10$", "$c/10$"),
    ("$1/100$", "$c/100$"),
    ("$1/1000$", "$c/1000$"),
    ("$1/10000$", "$c/10000$"),
]

TW, TH = 0.9, 2.2
GAP = 0.85


@figure("f2-07-serial-dilution", size=(w(0.95), 2.4),
        alt="A row of five test tubes. The first, labelled stock, holds a deeply coloured dye at concentration c."
            " Each tube to the right is paler than the one before, because an arrow marked take 1 part into 9 parts"
            " of water joins each tube to the next. The tubes are marked c, c over 10, c over 100, c over 1000 and"
            " c over 10000. The colour fades by a factor of ten at each step, so after five tubes it is one"
            " ten-thousandth of the start.")
def serial_dilution(c):
    for i, (frac, conc) in enumerate(STEPS):
        x0 = i * (TW + GAP)
        k = min(0.9, 0.15 + 0.17 * i)        # the colour fades: more white at each step
        c.rounded_rect(x0, 0, x0 + TW, TH, 0.18, fill=tint("signal", k), color="ink", width=1.0)
        c.text((x0 + TW / 2, TH + 0.35), frac, pos="center", size="footnotesize")
        c.text((x0 + TW / 2, -0.4), conc, pos="center", size="footnotesize")
        if i:
            xp = (i - 1) * (TW + GAP) + TW
            c.arrow((xp + 0.05, TH / 2), (x0 - 0.05, TH / 2), width=0.8)
    xmid = (TW + GAP) * len(STEPS) / 2 - GAP / 2
    c.text((xmid - 0.3, -1.15), "each step: 1 part into 9 parts of water", pos="center", size="footnotesize")
