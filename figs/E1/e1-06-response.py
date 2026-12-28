"""E1, Chapter 6, fig:e1-06-response (06-the-breeders-equation.md). The simulated response for each heritability, from
sims/E1/breeder/out/response.csv, with the line h squared times S and one single generation."""

import json

from _e1_06 import CODE, OUT, frame, sheet, table, w, words  # noqa: F401
from bhb.figlib import figure


@figure("e1-06-response", size=(w(0.9), 7.4 / 2.54), aspect="equal",
        alt="A graph of the response against the heritability from 0 to 1. Eleven points lie on a straight dashed line"
            " that rises from 0 at heritability 0 to 1.4 at heritability 1. A single hollow point at heritability 0.5"
            " lies a little below the line, at 0.61.")
def response(c):
    rows = table("response.csv")
    one = json.loads((OUT / "summary.json").read_text())["one_run_response"]
    assert len(rows) == 11 and round(one, 2) == 0.61
    assert all(abs(r["response"] - r["h2_times_s"]) < 0.02 for r in rows)
    sheet(c, 12.05, 7.4)
    f = frame(c, (0, 1), (0, 1.5), (1.0, 1.35, 11.5, 6.15), [i / 10 for i in range(11)], (0, 0.5, 1, 1.5),
              "heritability in the program", "response (standard deviations)")
    f.curve(([r["h2"] for r in rows], [r["h2_times_s"] for r in rows]), color="ink", width=1.0, dash="dashed")
    for r in rows:
        f.point(r["h2"], r["response"], color="accent", r=2.6)
    f.point(0.5, one, color="accent", hollow=True, r=2.6)
    c.text(f(0.52, one - 0.03), "a single generation", pos="right")
    c.point((1.55, 5.75), color="accent", r=2.6)
    words(c, 1.75, 5.75, "mean of 2,000 runs", pos="right")
    c.segment((1.35, 5.2), (1.75, 5.2), width=1.0, dash="dashed")
    c.label((1.8, 5.2), "h^2 S", pos="right")
