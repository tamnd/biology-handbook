"""F9, Chapter 12, fig:f9-12-chapter-map (index.md). Four stories with the same three steps."""

from _f9_12 import FAINT, SHADE, head, lines, number, w
from bhb.figlib import figure

W, H = w(1), 3.55
COLS = [(0.86, 2.24), (2.40, 3.78), (3.94, 5.25)]
ROWS = [
    ("smallpox", ["1", "2"], ["Onesimus,", "many others"], ["280 people in", "Boston, 1721"], ["a count"]),
    ("fevers", ["3"], ["people of the", "Andes, not named"], ["four alkaloids,", "1866 to 1868"], ["quinine"]),
    ("fevers", ["4"], ["Ge Hong's book,", "4th century"], ["sample 191,", "1971"], ["artemisinin"]),
    ("malaria", ["5"], ["many clinics", "in Vietnam"], ["trials of 1990", "and 1996"], ["fewer deaths"]),
]


@figure("f9-12-chapter-map", size=(W, H), aspect="equal",
        alt="A table of boxes in three columns with the heads who knew, what was tested, what came of it. Four rows. Smallpox: Onesimus and many others; 280 people "
        "in Boston, 1721; a count, sections 1 and 2. Fevers: people of the Andes, not named; four alkaloids, 1866 to 1868; quinine, section 3. Fevers: Ge Hong's "
        "book, 4th century; sample 191, 1971; artemisinin, section 4. Malaria: many clinics in Vietnam; trials of 1990 and 1996; fewer deaths, section 5. Under the "
        "rows runs a bar with the words Whose cure is it?, section 6.")
def chapter_map(c):
    c.view(0, W, 0, H)
    for (a, b), t in zip(COLS, ("who knew", "what was tested", "what came of it")):
        head(c, (a + b) / 2, H - 0.13, t)
    for k, (name, secs, *cells) in enumerate(ROWS):
        y = H - 0.58 - 0.68 * k
        head(c, 0.40, y + 0.12, name)
        for i, s in enumerate(secs):
            number(c, 0.40 + 0.24 * (i - (len(secs) - 1) / 2), y - 0.13, s)
        for j, ((a, b), words) in enumerate(zip(COLS, cells)):
            c.rounded_rect(a, y - 0.26, b, y + 0.26, 0.05, fill="white" if j < 2 else FAINT, color="ink", width=1.0)
            lines(c, (a + b) / 2, y + 0.085 * (len(words) - 1), words, step=0.17)
            if j < 2:
                c.arrow((b + 0.01, y), (COLS[j + 1][0] - 0.01, y), color="ink", width=1.1)
    c.rounded_rect(0.06, 0.05, W - 0.04, 0.41, 0.05, fill=SHADE, color="ink", width=1.0)
    number(c, 0.40, 0.23, 6)
    head(c, (COLS[0][0] + W) / 2, 0.23, "Whose cure is it?")
