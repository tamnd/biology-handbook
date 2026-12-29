"""M1, Chapter 1, fig:m1-01-size-gallery (section 3). Seven proteins and a ribosome at one scale."""

from _m1_01 import bar, protein, say, w, Inch
from bhb.figlib import figure

W, H = w(1), 3.55
S = 0.0180
UP = [("insulin", "insulin", "51", 0.33, 0), ("lysozyme", "lysozyme", "129", 1.02, 0), ("haemoglobin", "haemoglobin", "574", 1.86, 0), ("amylase", "amylase", "496", 2.75, 0),
      ("antibody", "antibody", "1,316", 3.80, 0), ("collagen", "collagen (a piece)", "90", 4.82, 90)]


@figure("m1-01-size-gallery", size=(W, H), aspect="equal",
        alt="Outlines at one scale above a bar of 10 nanometres. From left to right in the upper row: insulin, lysozyme, haemoglobin, amylase, an antibody in the form of a Y, "
            "and a short piece of a collagen rod. In the lower row a rubisco complex and a bacterial ribosome, which is by far the largest. Under each stands its name and its "
            "number of residues, and under the ribosome the words RNA and protein.")
def gallery(c):
    c.view(0, W * S, 0, H * S)
    p = Inch(c, S)
    for name, words, n, x, turn in UP:
        protein(p, name, x, 2.98, angle=turn, level=2)
        say(p, x, 2.37, words)
        say(p, x, 2.20, n)
    protein(p, "rubisco", 1.30, 1.24, level=2)
    say(p, 1.30, 0.32, "rubisco")
    say(p, 1.30, 0.15, "4,784")
    protein(p, "ribosome 70S", 3.10, 1.27, level=2)
    say(p, 3.10, 0.32, "bacterial ribosome")
    say(p, 3.10, 0.15, "RNA and protein")
    bar(p, 4.62, 1.00, 0.010, "10~nm")
