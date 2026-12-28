"""F3, Chapter 6, fig:f3-06-salt-like. The melting points of table salt, glycine and propanoic acid."""

from _f3_kit import CODE, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-06-salt-like",
    size=(4.75, 1.7),
    alt="A bar chart of melting point in degrees Celsius for three solids of about the same small size. Table"
    " salt, an ionic solid, melts near 801 degrees. Glycine melts near 233 degrees and sits high, close to"
    " the salt. Propanoic acid, a normal covalent molecule of about the same mass as glycine, melts near"
    " minus 21 degrees and is a liquid at room temperature. Glycine groups with the salt, not with the"
    " molecule of its own size.")
def salt_like(c):
    inch(c)
    k = 0.0036
    rows = (
        ("table salt", "a solid of ions", 801, "energy"),
        ("glycine", "a small molecule", 233, "accent"),
        ("propanoic acid", "a normal molecule", -21, "dna"),
    )
    for i, (name, note, t, col) in enumerate(rows):
        y = -0.42 * i
        lines(c, (-0.2, y), f"{name}|{note}", pos="left", align="right", gap=0)
        c.path(
            [(0, y - 0.11), (k * t, y - 0.11), (k * t, y + 0.11), (0, y + 0.11)],
            closed=True,
            color=None,
            fill=tint(col, 0.25),
        )
        c.text((max(k * t, 0) + 0.06, y), f"${t}$", pos="right")
    c.segment((0, 0.22), (0, -1.08), width=1.0)
    c.segment((-0.1, -1.08), (k * 850, -1.08), width=1.0)
    for t in (0, 200, 400, 600, 800):
        c.segment((k * t, -1.08), (k * t, -1.13), width=0.9)
        c.text((k * t, -1.15), str(t), pos="below")
    c.text((k * 400, -1.34), "melting point, degrees Celsius", pos="below")
