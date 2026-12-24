"""F3, Chapter 16, fig:mass-spectrum. The mass spectrum of ethanol, with the molecular ion and the base peak."""

from _f3_16 import CODE, stick, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A mass spectrum drawn as vertical lines on an axis marked mass over charge from 10 to 50 along the page and"
       " relative count up the page from 0 to 100. A tall line stands at 31, the base peak, reaching 100. A line at"
       " 45 reaches about 40, a line at 46 reaches about 25 and is ringed and labelled the molecular ion, mass 46."
       " Shorter lines stand at 29 and 15. A note reads the molecular ion gives the mass; the gap from 46 to 31 is a"
       " lost methyl group of mass 15. A small ethanol structure sits in the corner.")

# m/z : relative count, for the worked ethanol spectrum
LINES = [(15, 22), (29, 24), (31, 100), (45, 40), (46, 25)]


@figure("f3-16-mass-spectrum", size=(w(0.92), 3.1), aspect="auto", alt=ALT)
def mass_spectrum(c):
    c.axes(10, 50, 0, 100, xlabel=r"m/z", ylabel=r"\text{count}/\%",
           xticks=[10, 20, 30, 40, 50], yticks=[0, 50, 100])
    for mz, h in LINES:
        stick(c, mz, h, color="ink", width=1.4)
    c.text((31, 100), "base peak", pos="above", size="scriptsize", color="ink")
    c.circle((46, 25), 1.6, color="accent", width=1.0)
    c.text((46, 25), "molecular ion, 46", pos="right", size="scriptsize", color="accent")
    c.text((15, 22), "15", pos="above", size="scriptsize", color="mutedtext")
    c.text((29, 24), "29", pos="above left", size="scriptsize", color="mutedtext")
    c.text((45, 40), "45", pos="above", size="scriptsize", color="mutedtext")
    # the gap note and a small ethanol structure in the corner
    c.text((30, 72), "gap 46 to 31 is a lost methyl, 15", pos="right", size="scriptsize", color="mutedtext")
    c.label((16, 88), r"\mathrm{CH_3CH_2OH}", pos="right", size="scriptsize", color="ink")
