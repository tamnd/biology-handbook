"""M2, Chapter 13, fig:m2-13-more-than-its-own. Three tests of Krebs and Henseleit with and without a trace of ornithine."""

from _m2_13 import inch, lines
from bhb.figlib import figure

ROWS = ((2, 11.2, 50.0, 5.1, "7.6"), (4, 41.1, 82.8, 1.7, "24.5"), (5, 61.2, 112.8, 1.7, "30.4"))     # hours, urea as mm3 of gas
UP = 2.2 / 120


@figure(
    "m2-13-more-than-its-own",
    size=(5.3, 3.45),
    alt=(
        "Three pairs of bars, for 2, 4 and 5 hours: urea without ornithine, 11.2, 41.1 and 61.2 cubic millimetres, and"
        " with it, 50.0, 82.8 and 112.8. A small black bar in each group shows what the nitrogen of the ornithine could"
        " give: 5.1, 1.7 and 1.7. Above stand 7.6, 24.5 and 30.4."
    ))
def own(c):
    inch(c)
    for v in range(0, 101, 50):
        if v:
            c.segment((0.0, v * UP), (3.72, v * UP), color="light", width=0.6, layer=0)
        c.label((-0.08, v * UP), f"{v}", pos="left", gap=0)
    c.segment((0, 0), (3.72, 0), width=1.0)
    for k, (h, without, with_, own_, ratio) in enumerate(ROWS):
        x = 0.24 + 1.2 * k
        for dx, v, fill, edge in ((0.0, without, "white", "ink"), (0.32, with_, "series4", "series4"), (0.64, own_, "ink", "ink")):
            c.path([(x + dx, 0), (x + dx + 0.27, 0), (x + dx + 0.27, v * UP), (x + dx, v * UP)], closed=True, fill=fill, color=edge, width=1.0)
        c.text((x + 0.455, with_ * UP + 0.14), r"\textbf{" + ratio + "}", color="series4", halo=True)
        c.text((x + 0.44, -0.15), f"{h} hours")
    lines(c, (-0.34, 2.56), "urea made, as|mm³ of gas", pos="right", align="left")
    # the key
    x = 3.9
    for y, fill, edge, words in ((1.9, "white", "ink", "without|ornithine"), (1.36, "series4", "series4", "with a trace|of ornithine"),
                                 (0.76, "ink", "ink", "the most that|its nitrogen|could give")):
        c.path([(x, y - 0.07), (x + 0.14, y - 0.07), (x + 0.14, y + 0.07), (x, y + 0.07)], closed=True, fill=fill, color=edge, width=1.0)
        lines(c, (x + 0.2, y), words, pos="right", align="left")
    lines(c, (x, 0.12), "number above:|extra urea for|one ornithine", pos="right", align="left", color="series4")
