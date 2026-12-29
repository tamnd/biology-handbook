"""M1, Chapter 2, fig:m1-02-peptide-strip. The peptide ADHK in four waters."""

from _m1_02 import CODE, bead, card, inch, say, sign  # noqa: F401
from bhb.figlib import figure

PANELS = 4



@figure("m1-02-peptide-strip",
    size=(5.3, 2.3),
    alt="Four panels, each with the same chain of four beads A, D, H and K from left to right, with an amino end "
    "and a carboxyl end. Panel a, pH 2: plus signs at the amino end, on H and on K, no minus sign, net plus 3. "
    "Panel b, pH 5: plus signs at the amino end, on H and K, minus signs on D and at the carboxyl end, net plus"
    " 1. Panel c, pH 9.2: a plus sign on K only, minus signs on D and at the carboxyl end, net minus 1. Panel "
    "d, pH 12: minus signs on D and at the carboxyl end, net minus 2.")
def draw_peptide_strip(c):
    inch(c)
    # the state of the amino end, A, D, H, K and the carboxyl end at each pH
    for i, (name, ph, states, net) in enumerate(
        (
            ("(a)", "2", "+ 0++0", "+3"),
            ("(b)", "5", "+ -++-", "+1"),
            ("(c)", "9.2", "0 -0+-", "-1"),
            ("(d)", "12", "0 -00-", "-2"),
        )
    ):
        assert sum({"+": 1, "-": -1}.get(s, 0) for s in states) == int(net)
        x0, y0 = 2.68 * (i % 2), -1.17 * (i // 2)
        card(c, x0, y0 - 1.07, x0 + 2.6, y0)
        say(c, (x0 + 0.08, y0 - 0.17), f"{name}~pH {ph}", pos="right", gap=0)
        c.label((x0 + 2.5, y0 - 0.17), net, pos="left", gap=0, color="ink")
        say(c, (x0 + 2.22, y0 - 0.17), "net charge", pos="left", gap=0, color="ink")
        y, xs = y0 - 0.85, [x0 + 0.28 + 0.41 * k for k in range(6)]
        c.segment((xs[0] + 0.1, y), (xs[5] - 0.1, y), width=0.9)
        c.label((xs[0], y), r"\mathrm{N}", pos="center")
        c.label((xs[5], y), r"\mathrm{C}", pos="center")
        for x, a in zip(xs[1:5], "ADHK", strict=True):
            bead(c, (x, y), a, 0.12)
        for x, s in zip(xs, states, strict=True):
            if s != " ":
                sign(c, (x, y + 0.26), s, 0.075)
