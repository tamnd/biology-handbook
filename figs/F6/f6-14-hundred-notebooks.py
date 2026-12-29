"""F6, Chapter 14, fig:f6-14-hundred-notebooks (section 5). Of 100 notebooks that were run again (Pimentel and others, 2019)."""

from _f6_14 import STONE, say, w
from bhb.figlib import figure

W, H = w(0.94), 2.55
SAME, OTHER = 4, 20  # 4.03 and 24.11 - 4.03 = 20.08 percent


@figure("f6-14-hundred-notebooks", size=(W, H), aspect="equal",
        alt="A hundred small pages in ten columns and ten rows. 4 are black and gave the same results, 20 are grey "
            "and ran to the end without the same results, and 76 are white and stopped with an error.")
def hundred(c):
    c.view(0, W, 0, H)
    step, a, b = 0.245, 0.150, 0.185
    for i in range(100):
        x, y = 0.06 + step * (i // 10), 2.30 - step * (i % 10)
        fill = "ink" if i < SAME else STONE if i < SAME + OTHER else "white"
        f = 0.05
        c.polygon([(x, y), (x + a, y), (x + a, y + b - f), (x + a - f, y + b), (x, y + b)], fill=fill, color="ink", width=0.8)
    for y, fill, n, words in ((1.98, "ink", 4, "the same results"), (1.33, STONE, 20, "ran, other results"), (0.68, "white", 76, "stopped with an error")):
        c.polygon([(2.72, y - 0.09), (2.87, y - 0.09), (2.87, y + 0.045), (2.82, y + 0.095), (2.72, y + 0.095)], fill=fill, color="ink", width=0.8)
        say(c, 2.98, y, r"\textbf{" + str(n) + "}", pos="right")
        say(c, 3.22, y, words, pos="right")
