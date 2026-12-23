"""F1, Chapter 4, fig:opening-plate. The twenty numbers worth knowing by heart, laid out as a card of two columns of
ten, each entry a value with the organism it belongs to. The chapter in one view. Numbers from Cell Biology by the
Numbers [milo2015], the body counts from [sender2016], the carbon of all life from [baron2018].
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

LEFT = [
    (r"1\ \mu\mathrm{m}^3", "E. coli cell"),
    (r"2\ \mu\mathrm{m}", "E. coli, long"),
    (r"2000\ \mu\mathrm{m}^3", "human cell"),
    (r"110\ \mathrm{Da}", "amino acid"),
    (r"20\ \mathrm{nm}", "ribosome"),
    (r"70\,\%", "water in a cell"),
    (r"1.1\ \mathrm{g/mL}", "cell density"),
    (r"1\ \mathrm{nM}\approx 1", "per E. coli"),
    (r"3\times10^{6}", "proteins, E. coli"),
    (r"10^{10}", "proteins, human"),
]
RIGHT = [
    (r"2.5\ \mathrm{kJ/mol}", "thermal kick kT"),
    (r"50\ \mathrm{kJ/mol}", "ATP spent"),
    (r"50\ \mathrm{nt/s}", "transcription"),
    (r"20\ \mathrm{aa/s}", "translation"),
    (r"100\ \mu\mathrm{m}^2/\mathrm{s}", "protein diffusion"),
    (r"20\ \mathrm{min}", "E. coli doubling"),
    (r"3\times10^{13}", "human cells, body"),
    (r"3.8\times10^{13}", "bacteria, body"),
    (r"100\ \mathrm{W}", "person at rest"),
    (r"550\ \mathrm{Gt}", "carbon of all life"),
]


@figure("f1-04-opening-plate", size=(w(1), 3.6), aspect="auto",
        alt="A card headed numbers to know, laid out as two columns of ten short entries. Each entry gives a value and"
            " the organism it belongs to. The left column, sizes and counts: a bacterial cell one cubic micrometre; an"
            " Escherichia coli two micrometres long; a human cell two thousand cubic micrometres; an amino acid 110"
            " daltons; a ribosome 20 nanometres; water 70 percent of a cell by mass; a cell 1.1 grams per millilitre;"
            " one nanomolar about one molecule in an E. coli; three million proteins in an E. coli; ten billion"
            " proteins in a human cell. The right column, energy, rates, time and planet: thermal energy 2.5"
            " kilojoules per mole; ATP 50 kilojoules per mole; transcription 50 bases per second; translation 20 amino"
            " acids per second; a protein diffusing 100 square micrometres per second; E. coli doubling in 20 minutes;"
            " thirty trillion human cells in a body; thirty-eight trillion bacteria in a body; a resting person 100"
            " watts; all life 550 gigatonnes of carbon. Each number carries its organism, and the chapter adds the"
            " condition and the source.")
def opening_plate(c):
    c.rounded_rect(0.1, 0.3, 9.9, 11.7, 0.3, color="muted", width=1.0, fill=tint("ink", 0.98))
    c.text((5.0, 11.2), "Numbers to know", pos="center", size="large")
    c.text((2.5, 10.5), "sizes, masses and counts", pos="center", size="footnotesize", color="mutedtext")
    c.text((7.4, 10.5), "energy, rates, time and planet", pos="center", size="footnotesize", color="mutedtext")
    c.segment((4.95, 0.7), (4.95, 10.1), color="muted", width=0.4, dash="dotted")

    def column(items, xv, xo):
        for i, (value, org) in enumerate(items):
            y = 9.7 - i * 0.98
            c.label((xv, y), value, pos="right", size="footnotesize", color="ink")
            c.text((xo, y), org, pos="right", size="footnotesize", color="mutedtext")

    column(LEFT, 0.4, 2.45)
    column(RIGHT, 5.25, 7.3)
