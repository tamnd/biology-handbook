"""F3, Chapter 6, fig:salt-like. Glycine melts like a salt, not like a molecule of its own size."""

from _f3_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

# (label, melting point in degrees Celsius, note)
BARS = [
    (1.4, "table salt", 801, "an ionic solid"),
    (4.0, "glycine", 233, "behaves like a salt"),
    (6.6, "propanoic acid", -21, "a normal molecule"),
]

ALT = ("A bar chart of melting point in degrees Celsius for three solids of about the same small size. Table salt,"
       " an ionic solid, melts near 801 degrees. Glycine melts near 233 degrees and sits high, close to the salt."
       " Propanoic acid, a normal covalent molecule of about the same mass as glycine, melts near minus 21 degrees"
       " and is a liquid at room temperature. Glycine groups with the salt, not with the molecule of its own size.")


def Y(t, y0=0.9, y1=3.1, lo=-100, hi=900):
    return y0 + (t - lo) / (hi - lo) * (y1 - y0)


@figure("f3-06-salt-like", size=(w(0.9), 3.0), aspect="auto", alt=ALT)
def salt_like(c):
    base = Y(0)
    c.axes(0, 8.2, 0.9, 3.3, xlabel="", ylabel=r"\text{melting point}/^{\circ}\mathrm{C}",
           xticks=(), yticks=[Y(t) for t in (0, 200, 400, 600, 800)],
           yticklabels=["0", "200", "400", "600", "800"], origin=(0.3, base))
    for x, name, t, note in BARS:
        top = Y(t)
        col = "accent" if name == "glycine" else "ink"
        c.polygon([(x - 0.5, base), (x + 0.5, base), (x + 0.5, top), (x - 0.5, top)],
                  color=col, width=0.9, fill="light" if col == "ink" else None)
        c.text((x, base - 0.18), name, pos="center", size="footnotesize", color=col)
        c.text((x, base - 0.42), note, pos="center", size="footnotesize", color="mutedtext")
        c.label((x, top), f"{t}", pos="above", size="footnotesize", color=col)
