"""Write the extract of the data lab "Count the helpers" of M1, Chapter 13, and check it.

The rows are the reviewed human proteins of UniProtKB that carry an EC number, which is the number of a reaction that an
enzyme speeds up. The table was asked from https://rest.uniprot.org/uniprotkb/stream with
  query   (organism_id:9606) AND (reviewed:true) AND (ec:*)
  format  tsv
  fields  accession,gene_primary,ec,cc_cofactor
on 2026-12-28, release 2026_04 of 4 November 2026 [@uniprothumancofactors2026]. Nothing was typed by hand.

Columns:
  accession   the entry in UniProtKB
  gene        the main symbol of the gene; empty when UniProt gives none
  ec          the EC numbers, parted by semicolons
  cofactors   the names of the cofactors in the entry, each once, in the order of the alphabet, parted by semicolons;
              empty when the entry names none

An empty field means that nobody has written a cofactor into the entry. It does not mean that the enzyme needs none. UniProt
writes a molecule that is changed in the reaction and leaves, such as NAD, as a substrate and not as a cofactor.

Run: python fetch.py FILE.tsv   writes extract/human-cofactors.csv from the downloaded table, then SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and prints the counts, and writes nothing
The script needs only the Python standard library and no network.
"""

import collections
import csv
import hashlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "human-cofactors.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["accession", "gene", "ec", "cofactors"]


def extract(path):
    """The text of the extract from the table of UniProt."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    with open(path, encoding="utf-8", newline="") as f:
        table = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        next(table)
        for accession, gene, ec, cofactor in sorted(table):
            names = sorted(set(re.findall(r"Name=(.+?); Xref=", cofactor)))
            w.writerow([accession, gene, ";".join(ec.split("; ")), ";".join(names)])
    return buf.getvalue()


def counts(text):
    """How many proteins there are, how many name a cofactor, and how often each name comes."""
    rows = list(csv.DictReader(io.StringIO(text)))
    names = collections.Counter(n for r in rows for n in r["cofactors"].split(";") if n)
    return len(rows), sum(1 for r in rows if r["cofactors"]), names


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        with open(OUT, encoding="utf-8", newline="") as f:
            text = f.read()
        line = f"{hashlib.sha256(text.encode()).hexdigest()}  extract/human-cofactors.csv\n"
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line
        total, named, names = counts(text)
        print("The extract has the sum of SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        print(f"{total} proteins, {named} with a cofactor")
        for name, n in names.most_common():
            print(f"{n:5d}  {name}")
        return 0 if same else 1
    if len(args) != 1:
        print(__doc__)
        return 2
    data = extract(args[0]).encode()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/human-cofactors.csv\n")
    print(f"{data.count(10) - 1} rows in extract/human-cofactors.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
