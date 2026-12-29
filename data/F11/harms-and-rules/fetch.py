"""Make extract/harms-and-rules.csv: 13 harms or alarms of 1900 to 2026, each with a rule that came after it.

The rows are typed by hand from the sources in CITATION.md, because no source has them in one table. The author of the chapter chose
the pairs. A pair says that a source names the harm or alarm as one reason for the rule, or that the two stand side by side in the
history of the subject (column link). It does not say that the rule came from this harm only.

began:  the first year that a source gives for the harm.
public: the year in which it became known outside the circle of those who did it.
The numbers are whole years, so a gap of 1 can be two weeks or 23 months.

Run: python -I fetch.py
     writes the extract and SHA256SUMS here. It asks no server.
"""

import csv
import hashlib
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
HEAD = ["lane", "harm_or_alarm", "began", "public", "rule", "rule_place", "rule_year", "link", "refs"]
ROWS = [
    ["people", "a vaccine trial with babies in Luebeck", 1929, 1930, "circular on new treatments and experiments", "Germany", 1931,
     "side by side", "ghooi2011 white2020"],
    ["people", "a study of untreated illness in Macon County", 1932, 1972, "National Research Act", "United States", 1974,
     "named as a reason", "tobin2022 nra1974"],
    ["people", "a liquid medicine sold without a test of safety", 1937, 1937, "Federal Food, Drug, and Cosmetic Act", "United States", 1938,
     "named as a reason", "fdaelixir fdca1938"],
    ["people", "experiments on prisoners in the camps", 1939, 1946, "Nuremberg Code", "a court in Nuremberg", 1947,
     "named as a reason", "harvardnmt nurembergcode1947"],
    ["people", "thalidomide", 1957, 1961, "Drug Amendments", "United States", 1962, "named as a reason", "vargesson2015 nlmkelsey drugamend1962"],
    ["people", "a first trial of an antibody in London", 2006, 2006, "guideline on first trials in people", "European Union", 2007,
     "side by side", "esg2006 ema2017firstinhuman"],
    ["genes", "gene tests of workers of a railway", 2001, 2001, "Genetic Information Nondiscrimination Act", "United States", 2008,
     "named as a reason", "genomegovbnsf gina2008"],
    ["genes", "birth of children with edited genes", 2018, 2018, "amendment of the criminal law", "China", 2021, "named as a reason",
     "xue2022"],
    ["animals", "the dog Pepper, taken and used in a laboratory", 1965, 1965, "Laboratory Animal Welfare Act", "United States", 1966,
     "named as a reason", "kirk2021 lawa1966"],
    ["wild places", "wide use of DDT on fields", 1945, 1962, "end of its use on crops", "United States", 1972, "named as a reason",
     "epaddt epaddt1975"],
    ["wild places", "a patent on turmeric for wounds", 1995, 1996, "Nagoya Protocol", "treaty of many countries", 2010, "side by side",
     "wipoturmeric cbdnagoyab"],
    ["safety and weapons", "the first large attack with gas", 1915, 1915, "Geneva Protocol", "treaty of many countries", 1925,
     "named as a reason", "opcwhistory"],
    ["safety and weapons", "infections caught in a laboratory", 2004, 2004, "regulation on the safety of laboratories", "China", 2004,
     "side by side", "cao2021"],
]

out = HERE / "extract" / "harms-and-rules.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/harms-and-rules.csv\n", encoding="utf-8")
for r in sorted(ROWS, key=lambda r: r[6] - r[2]):
    print(f"{r[6] - r[2]:3d} years from the start, {r[6] - r[3]:3d} from the news: {r[1]} -> {r[4]}, {r[6]}")
print("median:", median(r[6] - r[2] for r in ROWS), "from the start,", median(r[6] - r[3] for r in ROWS), "from the news")
