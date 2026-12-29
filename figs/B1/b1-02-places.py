"""B1, Chapter 2, fig:b1-02-places (section 2). Flasks opened in six places. Data: Pasteur 1861 (pasteur1861) and Balard 1865 (balard1865)."""

from _b1_02 import head, say, w
from bhb.figlib import figure

W, H = w(1), 3.00
ROWS = [("1860", [("glacier, 2,000 m", 1, 20), ("Jura, 850 m", 5, 20), ("open country", 8, 20)]),
        ("1864", [("lecture hall", 5, 19), ("on its dome", 6, 19), ("garden, poplars", 16, 18)])]


@figure("b1-02-places", size=(W, H), aspect="equal",
        alt="Six rows of dots. One dot is one flask, and a filled dot is a flask with growth. Above, 1860: glacier at 2,000 metres, 1 of 20; Jura mountains at 850 "
            "metres, 5 of 20; open country below the Jura, 8 of 20. Below, 1864: lecture hall 5 of 19, on the dome 6 of 19, garden under poplars 16 of 18.")
def places(c):
    c.view(0, W, 0, H)
    y = H - 0.16
    for year, rows in ROWS:
        head(c, 0.02, y, year, pos="right")
        y -= 0.33
        for name, hit, n in rows:
            say(c, 0.02, y, name, pos="right")
            for k in range(n):
                c.circle((1.62 + 0.152 * k, y), 0.056, fill="accent" if k < hit else "white", color="ink", width=0.8)
            say(c, W - 0.02, y, f"{hit} of {n}", pos="left")
            y -= 0.33
        y -= 0.13
        if year == "1860":
            c.path([(0.02, y + 0.23), (W - 0.02, y + 0.23)], color="light", width=0.8)
