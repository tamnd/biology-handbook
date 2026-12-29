"""F6, Chapter 2, fig:f6-02-boxes. The memory after each line of examples/F6/c02mass."""

from _f6_02 import CODE, NEW, cell, code, screen, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.1)
MASS, BAG = 3950, 150
assert MASS - BAG == 3800
ROWS = (("massGrams := 3950", ("3950", True), None, None),
        ("bagGrams := 150", ("3950", False), ("150", True), None),
        ("massGrams = massGrams - bagGrams", ("3800", True), ("150", False), None),
        ('fmt.Println(massGrams, "g")', ("3800", False), ("150", False), "3800 g"))


@figure("f6-02-boxes", size=SIZE, aspect="equal",
        alt="Four rows, one for each line of the program, with the line on the left and the memory on the right. After"
            " the first line there is one box with the name massGrams and the value 3950. After the second line a box"
            " bagGrams with 150 stands beside it. After the third line massGrams holds 3800, on a tint because it has"
            " changed, and bagGrams still holds 150. After the fourth line the boxes are the same and the screen shows"
            " 3800 g.")
def boxes(c):
    sheet(c, *SIZE)
    words(c, 0.02, 2.87, "the line", pos="right", color="mutedtext")
    words(c, 3.37, 2.87, "the memory after it", color="mutedtext")
    words(c, 4.79, 2.87, "the screen", color="mutedtext")
    for i, (line, mass, bag, out) in enumerate(ROWS):
        y = 2.12 - 0.68 * i
        if i:
            c.segment((0.02, y + 0.555), (5.15, y + 0.555), color="light", width=0.6)
        code(c, 0.02, y + 0.15, line.replace('"', "\\textquotedbl{}"), pos="right")
        cell(c, 2.5, y, 0.8, "massGrams", mass[0], NEW if mass[1] else "white")
        if bag:
            cell(c, 3.52, y, 0.7, "bagGrams", bag[0], NEW if bag[1] else "white")
        if out:
            screen(c, 4.45, y, 0.68, [out])
