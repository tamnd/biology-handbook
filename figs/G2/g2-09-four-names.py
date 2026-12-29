"""G2, Chapter 9, fig:g2-09-four-names. The same base on four rulers, and the four names of its change."""

from _g2_09 import CODE, CODON, FIVE, PAIR, THREE, THREE_LETTERS, card, gene, inch, letters, say  # noqa: F401
from bhb.figlib import figure

TOP = 5227071


@figure(
    "g2-09-four-names",
    size=(5.29, 3.5),
    alt=(
        "Fifteen base pairs of the beta-globin gene. The upper strand reads 5' ACT CCT GAG GAG AAG 3' and the lower strand 3' TGA GGA CTC CTC TTC 5'. Three rulers above "
        "give the first, the marked and the last base: chromosome 11, 5,227,009, 5,227,002 and 5,226,995; place in the gene 63, 70 and 77; "
        "coding letter 13, 20 and 27. Below stand the codons 5 to 9: Thr, Pro, Glu, Glu, Lys. Four cards give the change of the marked pair: "
        "T to A at 5,227,002, A to T at place 70, c.20A>T, and p.Glu7Val."
    ))
def four_names(c):
    inch(c)
    s, step, x0 = gene()(63, 15), 0.235, 1.72
    x = lambda p: x0 + (p - 63) * step  # noqa: E731
    y = 2.05
    for row, (words, name) in enumerate(
        (
            ("chromosome 11", lambda p: f"${TOP - p + 1:,}$".replace(",", "{,}")),
            ("place in the gene", lambda p: f"${p}$"),
            ("coding letter", lambda p: f"${p - 50}$"),
        )
    ):
        h = 3.36 - 0.26 * row
        say(c, 0, h, words, pos="right", gap=0)
        c.path([(x(63) - 0.1, h - 0.12), (x(77) + 0.1, h - 0.12)], color="light", width=0.8)
        for p in (63, 70, 77):
            say(c, x(p), h, name(p))
    letters(c, x0, y + 0.24, s, step=step, long=0.2)
    letters(c, x0, y, "".join(PAIR[b] for b in s), step=step, long=0.18)
    for h, a, b in ((y + 0.34, FIVE, THREE), (y + 0.09, THREE, FIVE)):
        c.text((x(63) - 0.12, h), a, pos="left", gap=2.5)
        c.text((x(77) + 0.12, h), b, pos="right", gap=2.5)
    c.rounded_rect(x(70) - 0.128, y - 0.035, x(70) + 0.128, y + 0.5, 0.02, color="ink", width=2.0)
    say(c, 0, y + 0.34, "coding strand", pos="right", gap=0)
    say(c, 0, y + 0.09, "template strand", pos="right", gap=0)
    say(c, 0, y - 0.36, "codon", pos="right", gap=0)
    for k in range(5):
        a = x(63 + 3 * k)
        c.path([(a - 0.09, y - 0.08), (a + 2 * step + 0.09, y - 0.08)], width=1.2)
        name = THREE_LETTERS[CODON[s[3 * k : 3 * k + 3]]]
        say(c, a + step, y - 0.21, name)
        say(c, a + step, y - 0.42, f"${5 + k}$")
    cards = (
        ("chromosome 11", r"$5{,}227{,}002$ T$\to$A"),
        ("gene", r"$70$ A$\to$T"),
        ("coding DNA", r"c.20A$>$T"),
        ("protein", r"p.Glu7Val"),
    )
    left = 0.0
    for (a, b), w in zip(cards, (1.62, 1.05, 1.25, 1.2), strict=True):
        card(c, left, 0.52, left + w - 0.06, 1.15)
        say(c, left + w / 2 - 0.03, 1.0, a, color="muted")
        say(c, left + w / 2 - 0.03, 0.7, b)
        left += w + 0.03
