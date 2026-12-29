"""F9, Chapter 9, the opening plate. Four sheets of paper from Virginia, 1917 to 1931, and who read each of them
[@lombardo1985]. The words on the sheets are a short report and not a copy.
"""

from _f9_09 import CODE, arrow, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SHEETS = [
    ("1917, a letter", ("George Mallory", "asks for his", "child back"), ("read by", "the head of", "the institution")),
    ("1924, a trial", ("11 witnesses", "for the state,", "none for", "Carrie Buck"), ("read by", "three", "courts")),
    ("1927, a ruling", ("eight judges", "to one: the", "state may", "sterilise her"), ("read by", "the whole", "country")),
    ("1931, a school", ("Vivian Buck,", "aged seven,", "is on the list", "of honour"), ("read by", "historians,", "50 years later")),
]


@figure("f9-09-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="Four sheets of paper in a row, each with a year. 1917, a letter: George Mallory asks for his child back. "
            "1924, a trial: 11 witnesses for the state, none for Carrie Buck. 1927, a ruling: eight judges to one, the "
            "state may sterilise her. 1931, a school: Vivian Buck, aged seven, is on the list of honour. An arrow goes "
            "from each sheet down to its readers: the head of the institution, three courts, the whole country, and "
            "historians 50 years later.")
def plate(c):
    for i, (title, lines, readers) in enumerate(SHEETS):
        x0 = i * 2.7
        sheet(c, x0, 2.0, x0 + 2.45, 5.0, title, lines)
        arrow(c, (x0 + 1.22, 1.9), (x0 + 1.22, 1.25), color="accent")
        words(c, x0 + 1.22, 0.65, readers, color="accent")
