"""M2, Chapter 2, fig:m2-02-chapter-map (opening). The seven sections as round stops, and the map of the volume with ATP."""

from _m2_02 import inch, lines, say, w
from _m2_map import metabolic_map
from bhb.figlib import figure

W, H = w(1), 2.35
STOPS = ["bonds|cost", "lower|products", "distance", "three|cells", "a ladder", "paid|work", "a day"]


@figure("m2-02-chapter-map", size=(W, H), aspect="equal",
        alt="A row of seven round stops joined by a line: 1 bonds cost, 2 lower products, 3 distance, 4 three cells, 5 a ladder, 6 paid work, 7 a day. Above the "
            "row at the right stands the small map of metabolism of the volume in grey, with the coins of ATP lit in colour.")
def chapter_map(c):
    c.view(0, W, 0, H)
    inch(c)
    step = (W - 0.76) / 6
    y = 0.72
    c.path([(0.38, y), (0.38 + 6 * step, y)], color="muted", width=1.4)
    for k, words in enumerate(STOPS):
        x = 0.38 + k * step
        on = k in (2, 3)
        c.circle((x, y), 0.17, fill="accent" if on else "white", color="accent" if on else "ink", width=1.2)
        c.label((x, y), rf"\mathbf{{{k + 1}}}", pos="center", color="white" if on else "ink")
        lines(c, (x, y - 0.23), words, pos="below", gap=0)
    metabolic_map(c, lit=2, at=(W - 1.72, 1.12), width=1.7)
    say(c, W - 1.86, 1.72, "ATP on the map of the volume", pos="left", gap=0)
