"""F3, Chapter 8, fig:f3-08-sam. S-adenosylmethionine: a positive sulfur with three groups, and the methyl group
that moves."""

from _f3_kit import CODE, adenosine, dots, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-sam",
    size=(5.02, 3.0),
    alt="A drawing of S-adenosylmethionine. In the centre a sulfur atom carries a plus charge and joins three"
    " bonds. Up and to the left, a methyl group in red, drawn as a carbon with three hydrogens, marked"
    " with a small part positive sign and labelled the methyl that moves. To the right, the adenine and"
    " the sugar, labelled adenosyl, from ATP. Down and to the left, the methionine chain, with a plus"
    " charge on an amino nitrogen and a minus charge on a carboxyl group. A dashed arrow from a"
    " nucleophile at the upper left points at the methyl carbon from the side opposite the sulfur. A note"
    " reads the positive sulfur makes the methyl an electrophile and the rest a good leaving group.")
def draw_sam(c):
    inch(c)
    m = adenosine(
        c,
        (3.35, 0.95),
        b=0.3,
        end="S+",
        extra="M:C O5 160 - 1.7; Q1:H M 85; Q2:H M 230 >; Q3:H M 270 /; "
        "CD1 O5 262; CD2 CD1 202; CD3 CD2 262; ON:NH3+ CD3 322 /; CD4 CD3 202; OA:O CD4 142 =; OB:O- CD4 262",
        hi="M O5-M Q1 Q2 Q3 M-Q1 M>Q2 M/Q3",
    )
    c.label(m["M"] + (0.03, 0.09), r"\delta^{+}", pos="right", color="accent", gap=0)
    q = m["M"] + (-0.94, 0.342)
    c.label(q, f("Nu"), pos="center", color="dna")
    dots(c, q + (0.17, -0.062), -20, "dna")
    c.arrow(q + (0.25, -0.091), m["M"] + (-0.1, 0.036), color="dna", dash="dashed", width=1.1)
    c.text(q + (0, -0.12), "nucleophile", pos="below", color="dna")
    lines(c, m["M"] + (0, 0.42), "the methyl|that moves", pos="above", gap=0, color="accent")
    lines(c, (4.35, 0.45), "adenosyl,|from ATP", pos="right", align="left", gap=0)
    lines(c, m["CD3"] + (0.68, -0.32), "methionine|chain", pos="right", align="left", gap=0)
    lines(
        c,
        (3.0, -1.12),
        "the positive sulfur makes the methyl an electrophile|and the rest a good leaving group",
        pos="below",
        gap=0,
        color="muted",
    )
