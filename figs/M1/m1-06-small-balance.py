"""M1, Chapter 6, fig:m1-06-small-balance (section 4). The two large terms of the opening of ribonuclease A and what is left between them, at 25 °C and at the melting temperature."""

from _m1_06 import balance, head, inch, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.55
X0, S = 0.92, 0.0088                            # inches; inches for one kJ/mol


@figure("m1-06-small-balance", size=(W, H), aspect="equal",
        alt="Two pairs of bars. At 25 degrees Celsius the upper bar, the heat of opening, is 297 kilojoules per mole long and the lower bar, temperature times entropy, 255. "
            "A short green piece of 42 fills the gap between their ends. At 62 degrees both bars are 476 kilojoules per mole long and no gap is left.")
def small(c):
    inch(c)
    c.view(0, W, 0, H)
    for y, t, words in ((1.60, 25, "at 25 °C"), (0.30, 62.1, "at 62 °C")):
        dh, ts, dg = balance(t)
        head(c, 0.02, y + 0.80, words, pos="right")
        for dy, v, name, col in ((0.36, dh, r"$\Delta H$", "series1"), (0.0, ts, r"$T\Delta S$", "series2")):
            c.polygon([(X0, y + dy), (X0 + S * v, y + dy), (X0 + S * v, y + dy + 0.28), (X0, y + dy + 0.28)], fill=tint(col, 0.55), color=col, width=0.9)
            say(c, X0 - 0.06, y + dy + 0.14, name, pos="left")
            say(c, X0 + S * v / 2, y + dy + 0.14, f"{v:.0f}")
        if dg > 1:
            a, b = X0 + S * ts, X0 + S * dh
            c.polygon([(a, y), (b, y), (b, y + 0.28), (a, y + 0.28)], fill=tint("series3", 0.25), color="series3", width=0.9)
            lead(c, (b + 0.03, y + 0.14), (b + 0.30, y + 0.14))
            say(c, b + 0.32, y + 0.14, f"{dg:.0f} left over", pos="right")
        else:
            c.path([(X0 + S * dh, y - 0.08), (X0 + S * dh, y + 0.72)], color="ink", width=1.0, dash="dashed")
    say(c, W - 0.02, H - 0.15, "kJ/mol", pos="left")
