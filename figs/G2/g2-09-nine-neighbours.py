"""G2, Chapter 9, fig:g2-09-nine-neighbours. The nine codons that differ from GAG in one letter."""

from _g2_09 import B, CODE, CODON, FATE, THREE_LETTERS, card, fate, inch, say  # noqa: F401
from bhb.figlib import figure

NAMES = {"AAG": "haemoglobin C", "GTG": "haemoglobin S", "GCG": "G-Makassar", "CAG": "Machida"}
ORDER = [("AAG", "CAG", "TAG"), ("GTG", "GCG", "GGG"), ("GAT", "GAC", "GAA")]


@figure(
    "g2-09-nine-neighbours",
    size=(5.29, 3.35),
    alt=(
        "The codon GAG, Glu, stands at the top. Under it are three columns of three boxes. First letter changed: AAG Lys, haemoglobin C; CAG Gln, Machida; "
        "TAG stop, in black. Second letter changed: GTG Val, haemoglobin S; GCG Ala, G-Makassar; GGG Gly. Third letter changed: GAT Asp; GAC Asp; "
        "GAA Glu, in white because it is silent. The seven boxes with another amino acid are grey."
    ))
def nine_neighbours(c):
    inch(c)
    w, h, gx = 1.66, 0.62, 1.8
    c.rounded_rect(2.63 - 0.62, 2.98, 2.63 + 0.62, 3.32, 0.05, fill="white", color="ink", width=1.4)
    say(c, 2.63, 3.15, r"\textbf{GAG} \ Glu")
    for k, words in enumerate(("first letter", "second letter", "third letter")):
        x = 0.83 + k * gx
        c.arrow((2.63 + (k - 1) * 0.45, 2.97), (x, 2.74), color="muted", width=1.1)
        say(c, x, 2.6, words)
        assert set(ORDER[k]) == {"GAG"[:k] + b + "GAG"[k + 1 :] for b in B} - {"GAG"}
        for j, new in enumerate(ORDER[k]):
            y = 2.12 - j * (h + 0.09)
            kind = fate("GAG", new)
            tone = "white" if kind == "stop" else "ink"
            card(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=FATE[kind], color="ink")
            word = new[:k] + r"\textbf{\underline{" + new[k] + "}}" + new[k + 1 :]
            name = NAMES.get(new)
            up = 0.13 if name else 0
            say(c, x, y + up, word, pos="left", gap=3, color=tone)
            say(c, x, y + up, THREE_LETTERS[CODON[new]], pos="right", gap=3, color=tone)
            if name:
                say(c, x, y - 0.14, name, color=tone)
