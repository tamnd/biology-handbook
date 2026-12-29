"""F9, Chapter 10, fig:sims-accounts. The operations of 1845 to 1849 and the accounts of them: a paper of 1855
[@wall2006], the memoir of 1884 [@sims1884], and a book of 2023 [@dudley2024]. Equal steps for equal years.
"""

from _f9_10 import CODE, axis, box, bracket, leader, w, words  # noqa: F401
from bhb.figlib import figure


def at(year):
    """The place of a year on the line, in inches."""
    return (year - 1840) * 5.2 / 190


@figure("f9-10-sims-accounts", size=(w(1), 2.75), aspect="equal",
        alt="A time line from 1840 to 2030. A thick bar covers 1845 to 1849 with the label, the operations. Three "
            "dots stand to the right of it. 1855: a paper by Sims. 1884: his memoir, printed after his death. 2023: a "
            "book by J. C. Hallman, from other papers. A bracket from 1849 to 1884 reads: 35 years. Under the line, "
            "a dashed box reads: the women's own words, none found.")
def sims_accounts(c):
    axis(c, 0, 5.29, at, range(1850, 2030, 50), (1900, 1950, 2000))
    c.segment((at(1847), 0), (at(1847), 1.6), color="accent", width=0.7)
    box(c, at(1845), -0.08, at(1849), 0.08, fill="accent", color="accent")
    words(c, at(1847) + 0.03, 1.55, "1845 to 1849: the operations", color="accent")
    leader(c, at(1855), 1.2)
    words(c, at(1855) + 0.03, 1.15, "1855: a paper by Sims")
    leader(c, at(1884), 0.8)
    words(c, at(1884) + 0.03, 0.75, ["1884: his memoir,", "printed after his death"])
    leader(c, at(2023), 0.8)
    words(c, at(2023) - 0.03, 0.75, ["2023: a book by J. C. Hallman,", "from other papers"], pos="left")
    bracket(c, at(1849), at(1884), -0.33)
    c.text((at(1866.5), -0.47), "35 years", pos="center", size="footnotesize")
    box(c, 1.75, -0.85, 5.2, -0.5, dash="dashed", color="ink", width=0.9)
    c.text((3.475, -0.675), "the women's own words, none found", pos="center", size="footnotesize")
