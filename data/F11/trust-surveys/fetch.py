"""Work out the mean trust in scientists in 68 countries from the open file of the TISP survey, and write the extract.

The source is the file ds_final.csv of "The TISP Dataset" (doi.org/10.17605/OSF.IO/5C3QD), one row for each person who
answered, 45 MB. This script never copies a row of it: it writes one row for each country. The means are weighted with
the column WEIGHT_CNTRY, which makes the sample of a country fit its people by age, sex and education.

Two pictures of trust come from the same people:
  A  the mean of twelve items on "most scientists", for example honest or dishonest, each from 1 to 5;
  B  one question on confidence in scientists to act in the best interests of the public, from 1 to 5.
extract/wording.csv has the questions in the words of the English form.

The data are data from outside. The script reads them only as numbers and names.

Run: curl -sL https://osf.io/download/xjc4p/ | python3 -I fetch.py -   writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py FILE        the same from a file that you downloaded before
     python3 -I fetch.py --summary   downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the download: 2026-12-29.
"""

import collections
import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["trust-by-country.csv", "items-by-country.csv", "wording.csv"]
WORDING = [
    ("expert", "How expert or inexpert are most scientists?", "Very inexpert", "Very expert"),
    ("intellig", "How intelligent or unintelligent are most scientists?", "Very unintelligent", "Very intelligent"),
    ("qualified", "How qualified or unqualified are most scientists when it comes to conducting high-quality research?",
     "Very unqualified", "Very qualified"),
    ("honest", "How honest or dishonest are most scientists?", "Very dishonest", "Very honest"),
    ("ethical", "How ethical or unethical are most scientists?", "Very unethical", "Very ethical"),
    ("sincere", "How sincere or insincere are most scientists?", "Very insincere", "Very sincere"),
    ("concerned", "How concerned or not concerned are most scientists about people's wellbeing?", "Not concerned",
     "Very concerned"),
    ("improve", "How eager or uneager are most scientists to improve others' lives?", "Very uneager", "Very eager"),
    ("otherint", "How considerate or inconsiderate are most scientists of others' interests?", "Very inconsiderate",
     "Very considerate"),
    ("open", "How open are most scientists to feedback?", "Not open", "Very open"),
    ("trans", "How willing or unwilling are most scientists to be transparent?", "Very unwilling", "Very willing"),
    ("otherviews", "How much or little attention do scientists pay to others' views?", "Very little attention",
     "Very much attention"),
    ("confidence", "How much confidence do you have in scientists to act in the best interests of the public?",
     "No confidence at all", "A great deal of confidence"),
]
ITEMS = [w[0] for w in WORDING[:12]]


class Mean:
    """A weighted mean with its spread and the weighted share of answers of 4 or 5."""

    def __init__(self):
        self.n = self.w = self.s = self.q = self.high = 0

    def add(self, x, w):
        self.n += 1
        self.w += w
        self.s += w * x
        self.q += w * x * x
        self.high += w * (x >= 4)

    def mean(self):
        return self.s / self.w

    def spread(self):
        return math.sqrt(self.q / self.w - self.mean() ** 2)

    def share(self):
        return 100 * self.high / self.w


def number(text):
    try:
        return float(text.strip().replace(",", "."))
    except ValueError:
        return None


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def make(stream):
    csv.field_size_limit(10 ** 9)
    table = csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8-sig", newline=""), delimiter=";")
    people = collections.Counter()
    twelve, one = collections.defaultdict(Mean), collections.defaultdict(Mean)
    item = collections.defaultdict(Mean)
    for row in table:
        c = (row["COUNTRY_CODE"], row["COUNTRY_NAME"])
        people[c] += 1
        w = number(row["WEIGHT_CNTRY"])
        if w is None:
            continue
        x = [number(row["TRUST_SCI_" + k]) for k in ITEMS]
        if None not in x:
            twelve[c].add(sum(x) / 12, w)
        for k, v in zip(ITEMS, x):
            if v is not None:
                item[c, k].add(v, w)
        b = number(row["TRUST_PEW"])
        if b is not None:
            one[c].add(b, w)
    names = sorted(people, key=lambda c: c[1])
    write("trust-by-country.csv", ["code", "country", "people", "people_a", "mean_a", "sd_a", "people_b", "mean_b", "sd_b",
                                   "percent_4_or_5_b"],
          [[*c, people[c], twelve[c].n, f"{twelve[c].mean():.3f}", f"{twelve[c].spread():.3f}", one[c].n,
            f"{one[c].mean():.3f}", f"{one[c].spread():.3f}", f"{one[c].share():.1f}"] for c in names])
    write("items-by-country.csv", ["code", "country"] + ["percent_4_or_5_" + k for k in ITEMS],
          [[*c] + [f"{item[c, k].share():.1f}" for k in ITEMS] for c in names])
    write("wording.csv", ["item", "question", "answer_1", "answer_5"], WORDING)


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def seal():
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  extract/{name}\n" for name in FILES)


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        for line in f:
            want, name = line.split()
            print("ok   " if digest(os.path.basename(name)) == want else "FAULT", name)
    with open(os.path.join(HERE, "extract", "trust-by-country.csv"), encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    a, b = [float(r["mean_a"]) for r in rows], [float(r["mean_b"]) for r in rows]
    n = len(rows)
    ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    r = cov / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    print(f"countries {n}, people {sum(int(r['people']) for r in rows)}")
    print(f"mean of the countries: A {ma:.2f}, B {mb:.2f}; correlation {r:.2f}")
    print(f"lowest and highest country: A {min(a):.2f} to {max(a):.2f}, B {min(b):.2f} to {max(b):.2f}")
    ra = {r["country"]: 1 + sum(x > float(r["mean_a"]) for x in a) for r in rows}
    rb = {r["country"]: 1 + sum(x > float(r["mean_b"]) for x in b) for r in rows}
    for c in sorted(ra, key=lambda c: rb[c] - ra[c]):
        if abs(rb[c] - ra[c]) >= 25:
            print(f"  {c}: place {ra[c]} by A, place {rb[c]} by B")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--summary":
        os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
        make(sys.stdin.buffer if sys.argv[1] == "-" else open(sys.argv[1], "rb"))
        seal()
    summary()
