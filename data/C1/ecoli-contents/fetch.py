"""Write the extract of the data lab "What fills a cell" of C1, Chapter 4: what one Escherichia coli cell is made of.

The rows have two kinds of number for one growing E. coli cell. `dry_mass_pct` is the share of the dry mass of a component,
from the classic table of Neidhardt (1990) as it is reproduced in Milo and Phillips (2015) and in BioNumbers (BNID 104954).
`count_per_cell` is the number of molecules of that kind in a cell of about one cubic micrometre, and `conc_mM` is the
concentration of an ion or a metabolite. Each value was typed from the paper in the column `source`; a number in a paper is a
fact, and no paper has them all in one file, so there is nothing to download. Each source was opened on 2026-12-22.

Water is 70 percent of the wet mass and is removed before the dry mass is weighed, so it has no `dry_mass_pct`.
The dry-mass shares are for strain B/r in exponential growth at 37 degrees Celsius with a doubling time of 40 minutes.

Run: python fetch.py           writes extract/ecoli-contents.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "ecoli-contents.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["component", "class", "dry_mass_pct", "count_per_cell", "conc_mM",
        "condition", "grade", "source", "doi", "note"]

MILO = "10.1201/9780429258770"

ROWS = [
    ["water", "small molecule", "", "2.0e10", "",
     "cell of about 1 um3, 70 percent water", "estimated", "milo2015", MILO,
     "Water is 70 percent of the wet mass. It is removed before the dry mass is weighed."],
    ["protein", "macromolecule", "55", "3.0e6", "",
     "dry-mass share: strain B/r, 40 min doubling, 37 C; count: cell of about 1 um3", "measured", "milo2015", MILO,
     "The count is 2 to 4 million. The primary dry-mass table is Neidhardt 1990."],
    ["RNA", "macromolecule", "20", "", "",
     "strain B/r, 40 min doubling, 37 C", "measured", "milo2015", MILO,
     "Most of the RNA is in ribosomes."],
    ["ribosome", "macromolecule", "", "1.8e4", "",
     "cell of about 1 um3, moderate growth", "measured", "bremer1996", "10.1128/ecosal.5.2.3",
     "The count is 8,000 at slow growth and 72,000 at fast growth."],
    ["messenger RNA", "macromolecule", "", "3.0e3", "",
     "growing cell", "estimated", "milo2015", MILO,
     "A few thousand messenger RNA molecules at any moment."],
    ["DNA", "macromolecule", "3.1", "1", "",
     "one chromosome of 4.64 million base pairs", "measured", "milo2015", MILO,
     "One or two copies of the chromosome in a growing cell."],
    ["lipid", "macromolecule", "9.1", "", "",
     "strain B/r, 40 min doubling, 37 C", "measured", "milo2015", MILO,
     "Most of the lipid is in the two membranes."],
    ["lipopolysaccharide", "macromolecule", "3.4", "", "",
     "strain B/r, 40 min doubling, 37 C", "measured", "milo2015", MILO,
     "On the outer face of the outer membrane."],
    ["cell wall (murein)", "macromolecule", "2.5", "", "",
     "strain B/r, 40 min doubling, 37 C", "measured", "milo2015", MILO,
     "The mesh that lies between the two membranes."],
    ["glycogen", "macromolecule", "2.5", "", "",
     "strain B/r, 40 min doubling, 37 C", "measured", "milo2015", MILO,
     "A store of sugar."],
    ["potassium ion", "ion", "", "1.4e8", "230",
     "strain K-12, glucose minimal medium, low osmolarity", "measured", "cayley1991", "10.1016/0022-2836(91)90212-O",
     "The main positive ion. 0.23 molal at low osmolarity, rising to 0.93 molal at high osmolarity."],
    ["glutamate", "metabolite", "", "1.0e8", "100",
     "strain K-12, glucose minimal medium, low osmolarity", "rule of thumb", "cayley1991", "10.1016/0022-2836(91)90212-O",
     "The main free negative ion of the cell."],
    ["other small molecules and ions", "small molecule", "4.0", "", "",
     "dry-mass share of the soluble pool", "measured", "milo2015", MILO,
     "Free amino acids, nucleotides, sugars, and the ions magnesium, sodium and chloride."],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def check_rows():
    """The dry-mass shares must add up to about 100 percent."""
    total = sum(float(r[2]) for r in ROWS if r[2])
    assert 98.0 <= total <= 101.0, f"dry-mass shares add up to {total}, not about 100"
    for r in ROWS:
        assert len(r) == len(HEAD), f"row {r[0]} has the wrong number of columns"


def main():
    check_rows()
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/ecoli-contents.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(ROWS)} rows in extract/ecoli-contents.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
