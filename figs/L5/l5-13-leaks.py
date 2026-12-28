"""L5, Chapter 13, fig:l5-13-leaks (04-when-the-jar-leaks.md). How each broken assumption pushes the expected estimate, for a pond with 200 fish and 40 marked ones. Made-up numbers."""

from _l5_13 import CODE, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.0
N, M = 200, 40
share = {
    "fear of the trap": (0.5 * M) / (0.5 * M + (N - M)),
    "some leave, others come": (M - 10) / N,
    "marks lost": 0.8 * M / N,
    "newcomers": M / (N + 50),
    "deaths, equal for both": (0.75 * M) / (0.75 * N),
    "bold and shy fish": (30 * 3 + 10) / (100 * 3 + 100),
    "a taste for the trap": (2 * M) / (2 * M + (N - M)),
}
ROWS = [(k, M / v) for k, v in share.items()]
assert [round(v) for _, v in ROWS] == [360, 267, 250, 250, 200, 160, 120]
X0, X1, BASE, D = 2.0, 4.95, 0.5, 0.27


def place(v):
    return X0 + (X1 - X0) * (v - 100) / 300


@figure("l5-13-leaks", size=(W, H), aspect="equal",
        alt="Seven rows on one scale of fish, with an upright line at the true number, 200. An arrow in each row goes from there to the estimate. Fear of the trap: 360. Some leave, others"
            " come: 267. Marks lost: 250. Newcomers: 250. Deaths, equal for both: 200, a point with no arrow. Bold and shy fish: 160. A taste for the trap: 120. The arrows to the right are"
            " solid, those to the left are dashed.")
def leaks(c):
    c.view(0, W, 0, H)
    top = BASE + 0.2 + D * (len(ROWS) - 1)
    c.segment((place(N), BASE), (place(N), top + 0.2), color="ink", width=1.2)
    for v in (100, 200, 300, 400):
        c.segment((place(v), BASE - 0.04), (place(v), BASE + 0.04), color="ink", width=1.0)
        say(c, place(v), BASE - 0.14, str(v), color="mutedtext")
    c.segment((X0, BASE), (X1, BASE), color="ink", width=1.0)
    say(c, (X0 + X1) / 2, BASE - 0.36, "estimated number of fish")
    say(c, place(150), top + 0.34, "too low")
    say(c, place(280), top + 0.34, "too high")
    for k, (name, v) in enumerate(ROWS):
        y = top - D * k
        say(c, 0.0, y, name, pos="right")
        if round(v) == N:
            c.circle((place(N), y), 0.05, color="ink", fill="accent", width=0.8)
            say(c, place(N) + 0.08, y, f"{v:.0f}", pos="right")
            continue
        up = v > N
        c.path([(place(N), y), (place(v), y)], color="accent" if up else "rna", width=2.0, dash="solid" if up else "dashed", arrow="->")
        say(c, place(v) + (0.05 if up else -0.05), y, f"{v:.0f}", pos="right" if up else "left")
