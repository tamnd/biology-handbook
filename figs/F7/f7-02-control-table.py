"""F7, Chapter 2, fig:f7-02-control-table. Seven controls and the lie that each one catches."""

from _f7_02 import CODE, PALE, SHADE, antibody, band, blob, card, flask, head, inch, lines, say, tube  # noqa: F401
from bhb.figlib import figure

W, H = 1.26, 1.62


def blank(c, x, y):
    tube(c, x - 0.22, y, fill="#E7E9ED")
    tube(c, x + 0.22, y, fill="#E7E9ED")
    c.circle((x + 0.22, y - 0.1), 0.035, fill="series1", color=None)
    c.text((x - 0.22, y - 0.34), "0")


def water(c, x, y):
    tube(c, x - 0.25, y, fill="#CFE3F5")
    c.spline([(x + 0.16 + 0.05 * (-1) ** k, y - 0.2 + 0.066 * k) for k in range(7)], color="series2", width=1.2)
    c.spline([(x + 0.16 - 0.05 * (-1) ** k, y - 0.2 + 0.066 * k) for k in range(7)], color="series2", width=1.2)
    c.arrow((x + 0.08, y + 0.02), (x - 0.12, y - 0.02), color="muted", width=0.8)


def positive(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.2, x + 0.4, y + 0.2, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.2, y, 0.95, 0.28)
    c.polyline([(x + 0.1, y), (x + 0.17, y - 0.08), (x + 0.32, y + 0.1)], color="ink", width=1.8)


def spike(c, x, y):
    tube(c, x - 0.24, y - 0.03, fill="#F1E3C0")
    tube(c, x + 0.24, y - 0.03, fill="#E0C98C", level=0.7)
    c.circle((x + 0.24, y + 0.25), 0.035, fill="series1", color=None)
    c.arrow((x + 0.24, y + 0.2), (x + 0.24, y + 0.08), color="series1", width=0.9)


def load(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.24, x + 0.42, y + 0.24, 0.02, fill=PALE, color="ink", width=0.8)
    for dx, s in ((-0.2, 0.4), (0.2, 0.95)):
        band(c, x + dx, y + 0.11, s, 0.3)
        band(c, x + dx, y - 0.11, 0.35 if dx < 0 else 0.9, 0.3, "muted")


def second(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.3, x + 0.42, y - 0.23, 0.01, fill="#EFE9DC", color="ink", width=0.7)
    blob(c, x - 0.12, y - 0.12, 0.11, SHADE, seed=4)
    antibody(c, x + 0.2, y - 0.22, 0.42, color="#7E8796", light=True, turn=-6)


def untreated(c, x, y):
    flask(c, x - 0.26, y, "#CFE3F5")
    flask(c, x + 0.26, y, "#F2C9A8")


CARDS = [
    ("blank", blank, "light from|the kit"),
    ("no template", water, "stray DNA|was copied"),
    ("positive", positive, "the method|slept"),
    ("spike", spike, "the sample|hides it"),
    ("loading", load, "more sample,|not more X"),
    ("second only", second, "it sticks|by itself"),
    ("untreated", untreated, "it was so|before"),
]


@figure(
    "f7-02-control-table",
    size=(5.29, 3.5),
    alt=(
        "Seven cards, each with a picture, a name and a lie. Blank: light from the kit. No template: stray DNA. "
        "Positive control: the method slept. Spike: the sample hides it. Loading control: more sample. Second "
        "antibody only: it sticks by itself. Untreated: it was so before."
    ))
def table(c):
    inch(c)
    for k, (name, icon, lie) in enumerate(CARDS):
        row, i = divmod(k, 4)
        x = 0.64 + 1.33 * i + (0.665 if row else 0)
        y = -1.74 * row
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x, y + H / 2 - 0.15, name)
        icon(c, x, y + 0.14)
        c.segment((x - W / 2 + 0.1, y - 0.33), (x + W / 2 - 0.1, y - 0.33), color="light", width=0.8)
        lines(c, (x, y - 0.56), lie, color="series2")
