"""G2, Chapter 9, fig:g2-09-second-letter. The second letter sorts the amino acids by their love of water (Kyte and Doolittle 1982)."""

from itertools import combinations

from _g2_09 import B, CODE, CODON, bar, fate, inch, say
from bhb.figlib import figure, tint

KD = dict(
    zip(
        "ARNDCQEGHILKMFPSTWYV",
        [1.8, -4.5, -3.5, -3.5, 2.5, -3.5, -3.5, -0.4, -3.2, 4.5, 3.8, -3.9, 1.9, 2.8, -1.6, -0.8, -0.7, -0.9, -1.3, 4.2],
        strict=True,
    )
)
# the sideways place of each letter in its column
PLACE = {
    "T": {"I": 0, "V": -1, "L": 1, "F": 0, "M": 0},
    "C": {"A": 0, "T": -0.6, "S": 0.6, "P": 0},
    "A": {"Y": 0, "H": 1.45, "N": -1.5, "D": -0.75, "Q": 0, "E": 0.75, "K": 1.45},
    "G": {"C": 0, "G": -0.2, "S": -1.1, "W": 0.9, "R": 0},
}


def means():
    """The mean size of the step in hydropathy for the missense changes at each letter, and for any two amino acids."""
    out = []
    for k in range(3):
        steps = [
            abs(KD[CODON[o]] - KD[CODON[o[:k] + b + o[k + 1 :]]])
            for o in CODON
            for b in B
            if CODON[o] != "*" and b != o[k] and fate(o, o[:k] + b + o[k + 1 :]) == "missense"
        ]
        out.append(sum(steps) / len(steps))
    pairs = [abs(KD[a] - KD[b]) for a, b in combinations(KD, 2)]
    return [*out, sum(pairs) / len(pairs)]


@figure(
    "g2-09-second-letter",
    size=(5.29, 3.3),
    alt=(
        "Panel a: a chart with the hydropathy from -4.5 to 4.5 on the vertical axis and the second letter of the codon, T, C, A or G, on the horizontal one. "
        "The amino acids of T, namely I, V, L, F and M, all lie high. Those of C, A T S P, lie in the middle. Those of A, Y H N D Q E K, lie low. "
        "Those of G are spread, with C high and R lowest. Panel b: four bars with the mean step in hydropathy of a missense change: first letter 1.7, "
        "second letter 4.0, third letter 1.4, and any two amino acids 3.5."
    ))
def second_letter(c):
    inch(c)
    y0, s = 1.72, 0.27
    x = lambda k: 0.78 + 0.66 * k  # noqa: E731
    for k in range(4):
        bar(c, x(k) - 0.3, x(k) + 0.3, y0, 9 * s + 0.3, fill=tint("muted", 0.9), color=None, layer=0)
    c.path([(0.4, y0 - 4.5 * s), (0.4, y0 + 4.5 * s)], color="ink", width=0.8)
    for v in (-4, -2, 0, 2, 4):
        c.path([(0.36, y0 + v * s), (0.4, y0 + v * s)], color="ink", width=0.8)
        c.text((0.36, y0 + v * s), f"${v}$", pos="left", gap=2)
    for k, b in enumerate("TCAG"):
        have = {CODON[o] for o in CODON if o[1] == b} - {"*"}
        assert have == set(PLACE[b])
        for a, d in PLACE[b].items():
            c.text((x(k) + 0.155 * d, y0 + KD[a] * s), r"\smash{" + a + r"}\vphantom{H}")
        say(c, x(k), 0.24, r"\textbf{" + b + "}")
    say(c, (x(0) + x(3)) / 2, 0.05, "second letter")
    say(c, 0.05, 3.22, "(a)~hydropathy", pos="right", gap=0)
    # the bars
    x0, y1, t = 3.62, 0.62, 0.44
    say(c, 3.35, 3.22, "(b)~mean step", pos="right", gap=0)
    c.path([(x0 - 0.12, y1), (5.24, y1)], color="ink", width=0.8)
    for k, (v, words) in enumerate(zip(means(), ("1st", "2nd", "3rd", "any"), strict=True)):
        u = x0 + 0.12 + 0.42 * k
        c.path(
            [(u - 0.15, y1), (u + 0.15, y1), (u + 0.15, y1 + v * t), (u - 0.15, y1 + v * t)],
            closed=True, fill=tint("accent", 0.55) if k < 3 else "white", color="ink", width=0.8,
        )
        c.text((u, y1 + v * t), f"${v:.1f}$", pos="above", gap=2)
        say(c, u, y1 - 0.14, words)
    say(c, x0 + 0.75, 0.24, "letter")
