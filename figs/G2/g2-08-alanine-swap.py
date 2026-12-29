"""G2, Chapter 8, fig:g2-08-alanine-swap. The swap of 1962 and the counts of Table 2 of Chapeville and others."""

import numpy as np
from _g2_08 import AMINO, CODE, OLD2, RNA, Mol, end, inch, rows, say, tile, tipped, tint, trna  # noqa: F401
from bhb.figlib import figure

B = 0.195
ACID = "O1:O 0,0; C1 O1 30; O2:O C1 90 =; C2 C1 -30; N:NH2 C2 -90; "


def loaded(c, x, y, tail, hi):
    """The tRNA for cysteine with an amino acid, its anticodon at (x, y)."""
    for k, letter in enumerate("ACG"):
        tile(c, x + 0.18 * (k - 1), y, letter)
    end(c, (x - 0.27, y), 3, pos="left", gap=1)
    end(c, (x + 0.27, y), 5, pos="right", gap=1)
    q = trna(c, x, y + 0.14, 0.95, 1, 0.12, width=6)
    return Mol(c, q + (0.07, 0.0), ACID + tail, b=B, hi=hi, tone=AMINO)


@figure(
    "g2-08-alanine-swap",
    size=(5.3, 3.5),
    alt=(
        "Above, three drawings in a row. A transfer RNA for cysteine carries cysteine with an SH group. Nickel takes the "
        "sulfur away. The same transfer RNA now carries alanine with a CH3 group, and it pairs with the codon UGU. Below, "
        "pairs of bars show counts in new protein without and with a message of U and G. Cysteine on its own RNA: 162 and "
        "508. Alanine on its own RNA: 158 and 169. Alanine on the RNA for cysteine: 67 and 527."
    ))
def alanine_swap(c):
    inch(c)
    y = 2.3
    loaded(c, 0.3, y, "C3 C2 30; S:SH C3 -30", "S C3-S")
    say(c, 0.0, 2.02, "tRNA for cysteine", pos="right", gap=0)
    say(c, 1.0, 2.62, "cysteine")
    # the powder
    c.arrow((1.95, 3.1), (3.2, 3.1), color="muted", width=1.4)
    rng = np.random.default_rng(4)
    for _ in range(46):
        a, r = rng.uniform(0, 2 * np.pi), 0.24 * np.sqrt(rng.uniform())
        c.circle((2.55 + 1.35 * r * np.cos(a), 2.68 + 0.7 * r * np.sin(a)), rng.uniform(0.016, 0.034), n=12, fill=tint("muted", 0.35), color="muted", width=0.4)
    c.circle((2.55, 2.68), 0.1, fill="white", color="muted", width=0.4)
    c.text((2.55, 2.68), r"\textbf{S}", color=AMINO)
    say(c, 2.55, 3.26, "nickel")
    say(c, 2.55, 2.34, "takes the sulfur")
    x = 3.75
    loaded(c, x, y, "C3:CH3 C2 30", "C3 C2-C3")
    say(c, 4.45, 2.62, "alanine")
    tipped(c, [(x - 0.42, y - 0.34), (x + 0.6, y - 0.34)], size=0.08)
    for k, letter in enumerate("UGU"):
        tile(c, x + 0.18 * (k - 1), y - 0.23, letter)
    end(c, (x - 0.42, y - 0.34), 5, pos="left")
    end(c, (x + 0.6, y - 0.34), 3, pos="right")
    # the counts
    data = {}
    for r in rows("alanine-swap-1962", "counts.csv"):
        if r["table"] == "2" and r["measured"] == "protein":
            data[r["sample"], r["message"]] = float(r["cpm"])
    x0, s = 2.45, 2.45 / 560
    c.segment((x0, -0.02), (x0, 1.4), color="ink", width=0.7)
    for k, (sample, words, col) in enumerate((("cys", "cysteine on its own RNA", RNA), ("ala", "alanine on its own RNA", RNA), ("swapped", "alanine on the RNA for cysteine", AMINO))):
        v = 1.18 - 0.47 * k
        say(c, x0 - 0.07, v, words, pos="left", gap=0)
        for message, dy, f in (("none", 0.09, tint("muted", 0.6)), ("UG", -0.09, tint(col, 0.25))):
            n = data[sample, message]
            c.polygon([(x0, v + dy - 0.08), (x0 + n * s, v + dy - 0.08), (x0 + n * s, v + dy + 0.08), (x0, v + dy + 0.08)], fill=f, color="ink", width=0.5)
            say(c, x0 + n * s + 0.05, v + dy, f"{n:.0f}", pos="right", gap=0, size="footnotesize")
    say(c, x0 + 1.05, 1.27, "without message", pos="right", gap=0, size="footnotesize")
    say(c, x0 + 1.05, 0.62, "with message of U and G", pos="right", gap=0, size="footnotesize")
