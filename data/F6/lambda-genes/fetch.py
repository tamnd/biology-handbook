"""Download the record J02459.1 of phage lambda with its features and write a small table of its genes.

The extract has one row for each feature with the key CDS (a piece that the record gives as the code of a protein): strand, first
and last letter counted from 1 on the strand of the record, and the name that the record gives. The last three letters are the
stop codon. The names are copied with their faults: the record gives some names to several genes.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py          downloads, writes extract/genes.csv and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the counts of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "genes.csv")
GENOME = os.path.join(HERE, "..", "lambda-genome", "extract", "lambda.fasta")
URL = "https://www.ebi.ac.uk/ena/browser/api/embl/J02459.1"
SWAP = str.maketrans("ACGT", "TGCA")


def rows_of(record):
    """The rows of the table, from the text of the record."""
    for feature in re.split(r"\nFT   (?=\S)", record.split("\nSQ")[0]):
        if not feature.startswith("CDS"):
            continue
        place = feature.split("\n")[0].split()[1]
        whole = re.fullmatch(r"(complement\()?(\d+)\.\.(\d+)\)?", place)
        if not whole:
            raise SystemExit(f"a place that this script cannot read: {place}")
        name = re.search(r'/gene="([^"]*)"', feature) or re.search(r'/product="([^" ;(]*)', feature)
        yield ["-" if whole.group(1) else "+", whole.group(2), whole.group(3), name.group(1) if name else ""]


def count():
    with open(OUT, encoding="ascii", newline="") as f:
        genes = list(csv.DictReader(f))
    with open(GENOME, encoding="ascii") as f:
        dna = "".join(f.read().split("\n")[1:])
    starts, codons = {}, []
    for g in genes:
        piece = dna[int(g["first"]) - 1:int(g["last"])]
        if g["strand"] == "-":
            piece = piece[::-1].translate(SWAP)
        starts[piece[:3]] = starts.get(piece[:3], 0) + 1
        codons.append(len(piece) // 3 - 1)
        assert len(piece) % 3 == 0 and piece[-3:] in ("TAA", "TAG", "TGA")
    print(len(genes), "genes:", sum(g["strand"] == "+" for g in genes), "on the strand of the record")
    print("first codons:", starts)
    print("codons before the stop: from", min(codons), "to", max(codons), "and", sum(n >= 100 for n in codons), "genes with 100 or more")


def main():
    if "--count" not in sys.argv:
        request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            record = answer.read().decode("utf-8")
        with open(OUT, "w", encoding="ascii", newline="") as f:
            table = csv.writer(f, lineterminator="\n")
            table.writerow(["strand", "first", "last", "name"])
            table.writerows(rows_of(record))
        with open(OUT, "rb") as f, open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as s:
            s.write(f"{hashlib.sha256(f.read()).hexdigest()}  extract/genes.csv\n")
    count()


if __name__ == "__main__":
    main()
