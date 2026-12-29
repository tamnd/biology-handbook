"""Write the extracts of the data lab "How many first positives have the condition?" of M2, Chapter 16, and check them.

The rows are Table 1 and Table 2 of Sörensen and co-workers, on the first million babies in Sweden whose blood spots were
tested for 24 conditions, 15 November 2010 to 1 July 2019 [@sorensen2020]. The article is open under CC BY 4.0. Its text
is asked as XML from Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7423009/fullTextXML. The numbers are
taken from the XML by this script, and no number was typed by hand. All rows are counts of a whole country. There is
nothing about a single child in them.

extract/recalls.csv, from Table 1:
  group      the group of conditions, as the paper has it
  short      the short name of the paper
  recalls    babies who were called back after the first test
  true       of these, babies who had the condition
  false      of these, babies who did not have it
  b12        MMA/PA only: babies in `true` who lacked vitamin B12 and not an enzyme of their own; else 0
extract/second-test.csv, from Table 2:
  short, when (before or after the second test on the same blood spot began), recalls, true, false, b12, babies

Run: python fetch.py --write    asks Europe PMC once, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, adds the columns up, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7423009/fullTextXML"
ONE = os.path.join(HERE, "extract", "recalls.csv")
TWO = os.path.join(HERE, "extract", "second-test.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")


def rows(table):
    """The cells of a table, without the small raised numbers of its notes."""
    for tr in table.iter("tr"):
        cells = []
        for td in tr:
            for sup in list(td.iter("sup")):
                sup.text = ""
            cells.append(" ".join("".join(td.itertext()).split()))
        yield cells


def number(cell):
    """ "63 (15)" gives 63 and 15; "74" gives 74 and 0."""
    a = [int(x) for x in re.findall(r"\d+", cell.replace(",", ""))]
    return a[0], a[1] if len(a) > 1 else 0


def write(path, head, body):
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(head)
    w.writerows(body)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text.getvalue())


def fetch():
    ask = urllib.request.Request(URL, headers={"User-Agent": "python-urllib"})
    with urllib.request.urlopen(ask, timeout=90) as f:
        tables = [t for t in ET.parse(f).getroot().iter("table-wrap")]
    first, group = [], ""
    for r in rows(tables[0]):
        if len(r) == 9:
            group, r = r[0], r[1:]
        if len(r) != 8 or not re.match(r"\d", r[1]) or not r[0] or group == "Total":
            continue
        t, b = number(r[2])
        first.append([group, r[0], number(r[1])[0], t, number(r[5])[0], b])
    second, short = [], ""
    for r in rows(tables[1]):
        if r and r[0] and r[0] not in ("Before", "After"):
            short = r[0]
        if any(x in ("Before", "After") for x in r[:2]):
            r = r[-7:]
            t, b = number(r[3])
            second.append([short, r[0].lower(), number(r[2])[0], t, number(r[4])[0], b, number(r[6])[0]])
    write(ONE, ["group", "short", "recalls", "true", "false", "b12"], first)
    write(TWO, ["short", "when", "recalls", "true", "false", "b12", "babies"], second)
    with open(SUMS, "w", encoding="utf-8") as f:
        for p in (ONE, TWO):
            f.write(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")


def check():
    for line in open(SUMS, encoding="utf-8"):
        want, name = line.split()
        have = hashlib.sha256(open(os.path.join(HERE, name), "rb").read()).hexdigest()
        if want != have:
            sys.exit(f"{name}: the sum is not the one of SHA256SUMS")
    for p in (ONE, TWO):
        body = list(csv.DictReader(open(p, encoding="utf-8")))
        for r in body:
            if int(r["true"]) + int(r["false"]) != int(r["recalls"]):
                sys.exit(f"{r['short']}: true and false do not add up to the recalls")
        print(os.path.basename(p), len(body), "rows", {k: sum(int(r[k]) for r in body) for k in ("recalls", "true", "false", "b12")})


if __name__ == "__main__":
    if "--write" in sys.argv:
        fetch()
    check()
