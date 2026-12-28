"""E1, Chapter 15, fig:e1-15-myxoma-grades (03-hosts-and-their-parasites.md). Shares of the five grades among samples of
myxoma virus from the field in Australia. Data: the table of Fenner's counts in Dwyer and others 1990, ref dwyer1990."""

from _e1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

SHARES = (("1952 to 1955", (13.3, 20.0, 53.3, 13.3, 0.0)), ("1955 to 1958", (0.7, 5.3, 54.6, 24.1, 15.5)),
          ("1959 to 1963", (1.7, 11.1, 60.6, 21.8, 4.7)), ("1964 to 1966", (0.7, 0.3, 63.7, 34.0, 1.3)),
          ("1967 to 1969", (0.0, 0.0, 62.4, 35.8, 1.7)), ("1975 to 1981", (1.9, 3.3, 67.0, 27.8, 0.0)))
FILL = ("ink", "accent", tint("accent", 0.4), tint("accent", 0.72), "white")
GRADE = ("I", "II", "III", "IV", "V")
W, H = w(1), 3.0


@figure("e1-15-myxoma-grades", size=(W, H), aspect="equal",
        alt="Six stacked bars, one for each period from 1952 to 1981, with the shares of five grades. Grade III is the largest"
            " part of every bar, from 53 to 67 percent. Grade I falls from 13 percent to 2 or less.")
def myxoma(c):
    c.view(0, W, 0, H)
    x0, x1 = 1.08, W - 0.2
    k = (x1 - x0) / 100
    for v in range(0, 101, 20):
        c.segment((x0 + k * v, 0.48), (x0 + k * v, 2.52), color="light", width=0.5)
        c.text((x0 + k * v, 0.48), str(v), pos="below", size="footnotesize", tick=True)
    c.text((0.5 * (x0 + x1), 0.12), "share of the samples (percent)")
    for i, (years, parts) in enumerate(SHARES):
        y = 2.33 - 0.33 * i
        c.text((x0, y), years, pos="left", gap=5)
        x, total = x0, sum(parts)
        for v, fill in zip(parts, FILL, strict=True):
            if v:
                d = v * 100 / total * k
                c.polygon([(x, y - 0.11), (x + d, y - 0.11), (x + d, y + 0.11), (x, y + 0.11)], fill=fill, color="ink", width=0.6)
                x += d
    c.text((x0 - 0.02, 2.79), "grade", pos="left", gap=5)
    for j, (g, fill) in enumerate(zip(GRADE, FILL, strict=True)):
        x = x0 + 0.05 + 0.62 * j
        c.polygon([(x, 2.7), (x + 0.2, 2.7), (x + 0.2, 2.88), (x, 2.88)], fill=fill, color="ink", width=0.6)
        c.text((x + 0.2, 2.79), g, pos="right", gap=4)
