"""F3, Chapter 11, fig:f3-11-peptide-bond. The nitrogen of a peptide bond shares its pair, and the bond is between
single and double in length."""

from _f3_kit import CODE, Mol, Part, f, inch, lines, patch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-peptide-bond",
    size=(5.29, 2.4),
    alt="Two drawings of a peptide bond side by side. On the left, the amide group: a carbonyl carbon"
    " double-bonded up to an oxygen and single-bonded across to a nitrogen that carries a hydrogen, with"
    " the nitrogen lone pair drawn and a curved arrow showing it sharing toward the carbon-to-nitrogen"
    " bond, while a second arrow takes the pair of the double bond onto the oxygen; the flat six-atom"
    " group is shaded. On the right, a scale of carbon-to-nitrogen bond length: a mark at 0.127 nanometres"
    " labelled double bond, a mark at 0.147 nanometres labelled single bond, and a mark between them at"
    " 0.133 nanometres labelled peptide bond, nearer to the double bond. A note reads the nitrogen shares"
    " its pair, so the peptide bond is part double, short, stiff and hard to cut.")
def peptide_bond(c):
    inch(c)
    b = 0.5
    m = Mol(c, (0.75, 0.05), "C:C 0,0; O:O C 90 =; C1 C 210; N:N C -30; H:H N 270; C2 N 30", b=b, width=1.3, hi="C-N")
    m.patch("C1 O C2 H", "dna", k=0.86, r=0.12)
    q = m.lone("N", 90, color="accent")
    push(c, q + (-0.03, 0.03), m.mid("C", "N", 0.42) + (0.03, 0.06), bend=-0.12)
    push(c, m.mid("C", "O", 0.5) + (-0.05, 0), m["O"] + (-0.11, -0.02), bend=0.12)
    c.text((0.95, -0.93), "the flat peptide group", pos="center", color="dna")
    p = Part(c, (2.65, -0.05))

    def at(v):
        return (v - 0.125) * 96

    p.segment((0, 0), (2.45, 0), color="muted", width=1.0)
    for v, words, name, up, col in (
        (0.127, "0.127 nm", "double bond", -1, "ink"),
        (0.133, "0.133 nm", "peptide bond", 1, "accent"),
        (0.147, "0.147 nm", "single bond", -1, "ink"),
    ):
        p.point((at(v), 0), color=col, r=3.4)
        lines(
            p,
            (at(v) + (0.15 if v < 0.13 else 0), 0.09 * up),
            f"{name}|{words}" if up > 0 else f"{words}|{name}",
            pos="above" if up > 0 else "below",
            gap=0,
            color=col,
        )
    c.text((3.87, 0.75), "the length of the C–N bond".replace("–", "{-}"), pos="center")
    lines(
        c,
        (2.55, -1.12),
        "the nitrogen shares its pair, so the peptide bond is part double:|short, stiff and hard to cut",
        pos="below",
        gap=0,
        color="muted",
    )
