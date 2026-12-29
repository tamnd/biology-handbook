"""F11, Chapter 9, fig:f11-09-puna-papaya. The papaya harvest of Puna by year [@gonsalves2004, table 1]."""

from _f11_09 import CODE, box, inch, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

POUNDS = {1992: 53.010, 1993: 55.290, 1994: 55.525, 1995: 39.215, 1996: 34.195, 1997: 27.810, 1998: 26.750, 1999: 25.610,
          2000: 33.950, 2001: 40.290}                          # thousands of pounds in the source, here in millions


@figure("f11-09-puna-papaya", size=(w(1), 2.6), aspect="equal",
        alt="A bar chart of the papaya harvest of Puna for each year from 1992 to 2001, in million pounds. The bars read "
            "53.0, 55.3, 55.5, 39.2, 34.2, 27.8, 26.8, 25.6, 34.0 and 40.3. A mark at 1992 reads: virus found. A mark at "
            "1998 reads: new seed.")
def puna_papaya(c):
    inch(c)
    x0, unit, step = 0.32, 1.75 / 60, 0.49
    words(c, 0.0, 2.32, "million pounds")
    for v in (0, 20, 40, 60):
        if v:
            c.segment((x0, v * unit), (x0 + 10 * step, v * unit), color=tint("muted", 0.6), width=0.5)
        c.text((x0 - 0.05, v * unit), str(v), pos="left", size="footnotesize")
    tops = {}
    for k, (year, n) in enumerate(POUNDS.items()):
        x = x0 + step * (k + 0.5)
        box(c, x - 0.17, 0, x + 0.17, n * unit, fill=tint("series3", 0.35 if year >= 1998 else 0.72), width=0.8)
        box(c, x - 0.16, n * unit + 0.02, x + 0.16, n * unit + 0.16, fill="white", color="white", width=0.4)
        mid(c, x, n * unit + 0.09, f"{n + 1e-9:.1f}")
        mid(c, x, -0.13, str(year))
        tops[year] = (x, n * unit + 0.19)
    c.segment((x0, 0), (x0 + 10 * step, 0), color="ink", width=1.0)
    x, y = tops[1992]
    c.arrow((x, 2.02), (x, y), color="ink", width=1.1)
    mid(c, x + 0.36, 2.12, "virus found")
    x, y = tops[1998]
    c.arrow((x, 1.42), (x, y), color="ink", width=1.1)
    mid(c, x, 1.52, "new seed")
