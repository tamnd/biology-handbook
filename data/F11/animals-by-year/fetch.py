"""Make extract/: the yearly count of scientific procedures on living animals in Great Britain, 2014 to 2025.

Source: Home Office, "Annual statistics of scientific procedures on living animals, Great Britain 2025: data tables" (an ODS file of
2 MB, published in July 2026), tables 1.1, 1.2, 3.1, 7.4 and 8. Each row of the extract is a total for the whole country. No row stands
for one animal, one laboratory or one person.

Run: python -I fetch.py tables.ods
     reads a copy of the file, or downloads it to that place when it is not there, and writes the extract and SHA256SUMS here.
     The download is one request, and it names no person.
"""

import csv
import hashlib
import sys
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

URL = ("https://assets.publishing.service.gov.uk/media/6a5e16bd4763c49e9be693a5/"
       "annual-statistics-scientific-procedures-living-animals-2025-tables.ods")
SHA256 = "4db280208c28a9c43cd6827b7584b33ae98bcf0a93d06c8ecd6e4a876f1b3cf6"
HERE = Path(__file__).resolve().parent
T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
X = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
GROUPS = ["mice", "rats", "fish", "birds", "dogs, cats, horses and monkeys", "all other species"]
ORDER = ["sub-threshold", "mild", "moderate", "severe", "non-recovery"]


def tables(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    for table in root.iter(T + "table"):
        rows = []
        for row in table.iter(T + "table-row"):
            cells = []
            for cell in row:
                if cell.tag in (T + "table-cell", T + "covered-table-cell"):
                    n = int(cell.get(T + "number-columns-repeated", "1"))
                    text = " ".join("".join(p.itertext()) for p in cell.iter(X + "p"))
                    cells += [text] * (n if n < 60 else 1)
            rows.append(cells)
        yield table.get(T + "name"), rows


def number(text):
    return int(text.replace(",", ""))


def group(kind, species):
    if species.startswith("Mouse"):
        return "mice"
    if species.startswith("Rat "):
        return "rats"
    if kind == "Fish":
        return "fish"
    if kind == "Bird":
        return "birds"
    if kind == "Primate" or species.startswith(("Cat (", "Beagle", "Other dog", "Dog", "Horse")):
        return "dogs, cats, horses and monkeys"
    return "all other species"


def severity(text):
    return text.replace("Total - ", "").replace("Non - recovery", "non-recovery").replace("Sub threshold", "sub-threshold").lower()


def write(name, head, rows):
    with (HERE / "extract" / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main(path):
    if not path.exists():
        with urllib.request.urlopen(URL) as answer:
            path.write_bytes(answer.read())
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA256:
        sys.exit("the file is not the one that this extract was made from")
    data = dict(tables(path))
    years = {r[0]: r for r in data["Table_1_1"] if len(r) > 4 and r[1] == "Great Britain"}
    species = {}
    for r in data["Table_1_2"]:
        if r and r[0].isdigit() and r[1] == "Great Britain" and not r[2].startswith("Total"):
            old = species.get((r[0], group(r[2], r[3])), (0, 0))
            species[r[0], group(r[2], r[3])] = (old[0] + number(r[11]), old[1] + number(r[12]))
    rows = []
    for year in sorted({y for y, _ in species}):
        for g in GROUPS:
            a, b = species[year, g]
            rows.append([year, g, a, b, a + b])
        assert sum(r[4] for r in rows if r[0] == year) == number(years[year][4]), year
    write("species.csv", ["year", "group", "experiments", "breeding_of_genetically_altered_animals", "all_procedures"], rows)
    rows = []
    for name, kind, column in (("Table_3_1", "experiments", 11), ("Table_8", "breeding of genetically altered animals", 7)):
        for r in data[name]:
            if r and r[0].isdigit() and r[1].startswith("Total") and severity(r[3]) in ORDER:
                rows.append([r[0], kind, severity(r[3]), number(r[column])])
    rows.sort(key=lambda r: (r[0], r[1] != "experiments", ORDER.index(r[2])))
    for year in years:
        for kind, column in (("experiments", 2), ("breeding of genetically altered animals", 3)):
            if int(year) >= 2014:
                assert sum(r[3] for r in rows if r[0] == year and r[1] == kind) == number(years[year][column]), (year, kind)
    write("severity.csv", ["year", "kind", "severity", "procedures"], rows)
    names = ["basic research", "applied research", "protection of the environment", "preservation of species", "higher education",
             "forensic enquiries", "tests that a law asks for"]
    rows = []
    for r in data["Table_1_2"]:
        if r and r[0].isdigit() and r[1] == "Great Britain" and r[2].startswith("Total"):
            rows += [[r[0], n, number(v)] for n, v in zip(names, r[4:11])]
            assert sum(number(v) for v in r[4:11]) == number(years[r[0]][2])
    rows.sort(key=lambda r: (r[0], names.index(r[1])))
    write("purpose.csv", ["year", "purpose_of_the_experiment", "procedures"], rows)
    head = next(r for r in data["Table_7_4"] if r and r[0] == "Year")
    eye = next(i for i, name in enumerate(head) if "Eye irritation" in name)
    rows = sorted([r[0], number(r[eye])] for r in data["Table_7_4"] if r and r[0].isdigit() and r[2].startswith("Rabbit"))
    write("rabbit-eye-tests.csv", ["year", "procedures"], rows)
    files = sorted((HERE / "extract").glob("*.csv"))
    sums = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  extract/{f.name}\n" for f in files]
    (HERE / "SHA256SUMS").write_text("".join(sums), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
