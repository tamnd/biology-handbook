"""F7, Chapter 14, fig:f7-14-spectrum, the milestone of the chapter. Scan 10226 of PRIDE project PXD037983 with the fragments of its peptide."""

from _f7_14 import BLUE, CODE, RED, STAR, Plot, fragments, inch, letter, say, spectrum  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.6
ASKED = {9, 10, 11, 12}  # the steps that end at these y fragments are left for the reader


@figure(
    "f7-14-spectrum",
    size=(W, H),
    alt=(
        "Height from 0 to 100 against m/z from 100 to 1600. Fourteen blue peaks are named y1 to y14, from 175 to 1539. The tallest is y8 at 900.5, and y9 at 1063.6, y6 at 730.4, y11 at 1279.7 and y10 at 1178.6 follow. "
        "Small red peaks are b fragments, the tallest b2 at 216. Grey peaks have no name. Above the peaks a row of steps joins one y peak to the next. Each step has a letter: S, N, I, Q, L, I, G, then four question marks, then G and D."
    ))
def milestone(c):
    inch(c, W, H)
    f = Plot(c, (0.42, 0.5, 5.13, 2.6), (100, 1600), (0, 100))
    f.axes([200, 400, 600, 800, 1000, 1200, 1400, 1600], [0, 50, 100], "$m/z$", "", drop=0.38, tip=0.1)
    ions = fragments(STAR)
    tops = {}
    for mz, h in spectrum(10226):
        name = next((n for n, t in ions.items() if abs(t - mz) < 0.01), None)
        if name:
            tops[name] = (mz, h)
        elif h >= 0.6 and mz < 1600:
            f.stick(mz, h, color="muted", width=0.8)
    for (kind, k), (mz, h) in sorted(tops.items()):
        f.stick(mz, h, color=BLUE if kind == "y" else RED, width=1.6)
        x, y = f(mz, h)
        if kind == "y":
            dx = {1: -0.11}.get(k, 0)
            say(c, x + dx, y + 0.10, f"y$_{{{k}}}$", color=BLUE)
    say(c, 0.05, 2.8, "height", pos="right")
    x, y = f(*tops["b", 2])
    say(c, x + 0.07, y + 0.10, "b$_2$", color=RED)
    # the steps from one y fragment to the next
    y0 = 3.12
    places = [f(tops["y", k][0], 0)[0] for k in range(1, 15)]
    for x in places:
        c.segment((x, y0 - 0.07), (x, y0 + 0.07), color=BLUE, width=0.9)
    c.segment((places[0], y0), (places[-1], y0), color=BLUE, width=0.9)
    for k in range(2, 15):
        letter(c, (places[k - 2] + places[k - 1]) / 2, y0 + 0.2, "?" if k in ASKED else STAR[-k], bold=k in ASKED)
