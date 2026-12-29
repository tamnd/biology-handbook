"""F5, Chapter 8, fig:f5-08-blowfly-counts (03-blowflies-in-a-cage.md). The counts of Nicholson, one for every second
day, and a run of the delay equation with the fitted numbers of the program pomp."""

from _f5_08 import CODE, axes, flies, fly_model, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.5)


@figure("f5-08-blowfly-counts", size=SIZE,
        alt="Two graphs one above the other, with days from 0 to 360. Above, dots of counts rise to about nine peaks"
            " between about 4,000 and 9,000 flies and fall to a few hundred between them. Below, the line of the model has"
            " regular waves between 600 and 4,500 flies.")
def counts(c):
    sheet(c, *SIZE)
    xt = [(t, str(t)) for t in range(0, 361, 60)]
    f = axes(c, (0, 360), (0, 9000), (0.62, 1.86, 4.9, 3.02), [(t, "") for t, _ in xt],
             [(0, "0"), (4000, "4,000"), (8000, "8,000")], "", "adult flies, counted")
    for t, n in zip(*flies()):
        c.point(f(t, n), r=1.15)
    g = axes(c, (0, 360), (0, 5000), (0.62, 0.48, 4.9, 1.4), xt, [(0, "0"), (2000, "2,000"), (4000, "4,000")], "day",
             "adult flies, in the model")
    ts, ns = fly_model(360)
    c.path([g(t, n) for t, n in zip(ts[::5], ns[::5])], color="accent", width=1.3)
