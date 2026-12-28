"""F2, Chapter 16, fig:electron-transfer. Sodium gives an electron and chlorine takes it: oxidation and reduction
are two halves of one move."""

from _f2_16 import CODE, hop, shell, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-16-electron-transfer", size=(w(0.9), 1.95),
        alt="Two atoms with a single electron moving between them. On the left a sodium atom holds one loose outer"
            " electron, drawn as a small filled dot on its edge. A curved arrow carries that electron across to a"
            " chlorine atom on the right. Under the sodium a label reads loses an electron, oxidation, and it becomes a"
            " sodium ion with a plus charge. Under the chlorine a label reads gains an electron, reduction, and it"
            " becomes a chloride ion with a minus charge. A bracket over the whole move reads one electron transferred,"
            " one redox reaction.")
def electron_transfer(c):
    metal, gas = tint("energy", 0.45), "#a5cf95"
    shell(c, 0, 0, 0.43, [30], 0.19, r"\mathrm{Na}", metal)
    shell(c, 1.35, 0, 0.36, [15, 55, 95, 200, 240, 280, 325], 0.19, r"\mathrm{Cl}", gas, gap=150)
    hop(c, (0.42, 0.27), (0.98, 0.22), high=0.26)
    c.text((0.7, 0.55), "one electron", pos="above", color="accent")
    c.arrow((1.95, 0), (2.4, 0), width=1.4)
    c.circle((2.75, 0), 0.21, fill=metal, width=0.9)
    c.label((2.75, 0), r"\mathrm{Na^+}", pos="center")
    shell(c, 3.65, 0, 0.48, [22.5 + 45 * i for i in range(8)], 0.2, r"\mathrm{Cl^-}", gas)
    for x, word in ((0, r"oxidation:\\loses an electron"), (1.35, r"reduction:\\gains an electron")):
        c.arrow((x, -0.76), (x, -0.5), color="muted", width=0.9)
        lines(c, (x, -0.8), word, pos="below", gap=0)
    for x, word in ((2.75, r"a positive\\ion"), (3.65, r"a negative ion,\\a full shell")):
        lines(c, (x, -0.8), word, pos="below", gap=0)
