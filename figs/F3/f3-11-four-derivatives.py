"""F3, Chapter 11, fig:f3-11-four-derivatives. The same acyl group on an oxygen, a nitrogen, a sulphur and a second
acyl group."""

from _f3_11 import acyl
from _f3_kit import CODE, card, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-four-derivatives",
    size=(5.29, 2.2),
    alt="Four molecules in a row, each an acyl group R-C double bond O joined to a different atom, with the"
    " shared acyl part drawn the same in each. The ester: joined to O-R, labelled ester, found in fats."
    " The amide: joined to N with two hydrogens, labelled amide, found in proteins, with the"
    " carbon-to-nitrogen bond marked as the amide bond. The thioester: joined to S-R, labelled thioester,"
    " found in acetyl-CoA. The anhydride: joined to O-C double bond O-R, a second acyl group, labelled"
    " anhydride. Under the row a note reads one acyl group, four partners: oxygen, nitrogen, sulphur, and"
    " a second acyl group.")
def four_derivatives(c):
    inch(c)
    b = 0.32
    items = (
        ("ester", "OR", "", "found in fats"),
        ("amide", "NH2", "", "found in proteins"),
        ("thioester", "SR", "", "found in acetyl-CoA"),
        ("anhydride", "O", "; C2 X 30; O2 C2 90 =; R2:R C2 -30", "a second acyl group"),
    )
    for i, (name, x, more, note) in enumerate(items):
        m = 0.63 + 1.315 * i
        card(c, m - 0.63, -0.85, m + 0.63, 0.85)
        c.text((m, 0.68), name, pos="center")
        acyl(c, (m - (0.24 if more else 0.05), 0.02), x, b if not more else 0.25, more=more, hi="X C-X")
        c.text((m, -0.66), note, pos="center", color="muted")
    c.text((0.63 + 1.315 + 0.1, -0.42), "the amide bond", pos="center", color="accent")
    c.text(
        (2.6, -1.05),
        "one acyl group, four partners: oxygen, nitrogen, sulphur and a second acyl group",
        pos="center",
        color="muted",
    )
