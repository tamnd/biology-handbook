"""F2, Chapter 15, fig:opening-plate. The same drops of acid: water crashes, the buffer holds."""

from _f2_15 import CODE, drop, dropper, gauge, glass, w
from bhb.figlib import figure, tint


@figure("f2-15-opening-plate", size=(w(1), 2.95),
        alt="Two tall glasses side by side, each with a dropper of acid above it and an upright pH scale with a"
            " pointer beside it. The left glass holds plain water; a few drops of acid send its pointer crashing from"
            " the middle, near pH 7, almost to the bottom, near pH 2. The right glass holds a buffer; the same few"
            " drops of acid move its pointer by only a hair, and it stays near pH 7. A label reads the same drops of"
            " acid, two very different results. On the far right, a drawing of a drop of blood with the number pH 7.4"
            " printed on it.")
def opening_plate(c):
    for x, fill, words, reading in ((0, tint("water", 0.72), "plain water", 2.3), (2.3, tint("plastid", 0.6), "a buffer", 6.85)):
        glass(c, x, 0, 0.8, 1.35, fill)
        dropper(c, x, 1.55)
        c.text((x, -0.05), words, pos="below")
        at = gauge(c, x + 0.75, 0, 1.75, 0, 14, (0, 7, 14), reading)
        c.label((x + 0.81, 1.78), r"\mathrm{pH}", pos="above")
        if reading < 5:
            c.arrow((x + 1.16, at(7)), (x + 1.16, at(2.6)), color="accent", width=1.6)
    c.text((1.45, -0.36), "the same drops of acid, two very different results", pos="below", color="accent")
    drop(c, 4.15, 0.62, 0.36, "#d9695f")
    c.label((4.15, 0.55), r"\mathrm{pH}\ 7.4", color="white", pos="center")
    c.text((4.15, 0.22), "your blood", pos="below")
