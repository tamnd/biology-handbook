"""Write the extract of the data lab "Two plans, one ladder of genomes" of C1, Chapter 3, and check it.

Each row is one living thing with a sequenced genome. The row says its domain (`bacteria`, `archaea` or `eukaryota`),
its plan (`prokaryote` or `eukaryote`), whether it has a nucleus (`has_nucleus`), the size of its genome in base pairs
(`genome_bp`) and, where the source gives one, the number of genes that code for a protein (`protein_genes`). The numbers
were typed from the papers in the column `source` (keys of refs/). A genome size in a paper is a fact, and no paper has
all of them in one file, so there is nothing to download. Each paper was opened on 2026-12-22.

`grade` is `measured` or `estimated` (the note says when a value still had gaps or was an estimate).

Run: python fetch.py           writes extract/cell-plans.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "cell-plans.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["organism", "common", "domain", "plan", "has_nucleus", "genome_bp", "protein_genes",
        "condition", "grade", "source", "doi", "note"]

ROWS = [
    ["mycoplasmoides-genitalium", "", "bacteria", "prokaryote", "no", 580070, 470,
     "strain G-37", "measured", "fraser1995", "10.1126/science.270.5235.397",
     "The paper calls the species Mycoplasma genitalium. One of the smallest genomes of a free-living cell."],
    ["haloferax-volcanii", "", "archaea", "prokaryote", "no", 4013450, "",
     "strain DS2, the sum of five pieces", "measured", "hartman2010", "10.1371/journal.pone.0009605",
     "One large chromosome of about 2.85 million base pairs and four smaller pieces."],
    ["escherichia-coli", "", "bacteria", "prokaryote", "no", 4639221, 4288,
     "strain K-12 MG1655", "measured", "blattner1997", "10.1126/science.277.5331.1453", ""],
    ["saccharomyces-cerevisiae", "baker's yeast", "eukaryota", "eukaryote", "yes", 12068000, "",
     "the sequence of 16 chromosomes", "measured", "goffeau1996", "10.1126/science.274.5287.546", ""],
    ["caenorhabditis-elegans", "roundworm", "eukaryota", "eukaryote", "yes", 97000000, "",
     "the sequence of 1998", "measured", "celegans1998", "10.1126/science.282.5396.2012",
     "The sequence still had gaps."],
    ["arabidopsis-thaliana", "thale cress", "eukaryota", "eukaryote", "yes", 125000000, "",
     "the whole genome, with an estimate of the gaps", "estimated", "arabidopsis2000", "10.1038/35048692", ""],
    ["homo-sapiens", "human", "eukaryota", "eukaryote", "yes", 3055000000, 19969,
     "one set of 23 chromosomes, cell line CHM13", "measured", "nurk2022", "10.1126/science.abj6987", ""],
    ["tmesipteris-oblanceolata", "fork fern", "eukaryota", "eukaryote", "yes", 160450000000, "",
     "amount of DNA in each nucleus", "measured", "fernandez2024", "10.1016/j.isci.2024.109889",
     "The largest genome of a eukaryote known in 2024."],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/cell-plans.csv\n"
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
    print(f"{len(ROWS)} rows in extract/cell-plans.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
