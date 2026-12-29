"""Write the extracts of the data set "Which codons have changed" of G2, Chapter 15, and check them.

The input is the list "The Genetic Codes", version 4.5, compiled by Andrzej Elzanowski and Jim Ostell, in the copy that the Biopython
project keeps (https://github.com/biopython/biopython, Bio/Data/CodonTable.py), read on 2026-12-29. The list has 27 tables with
numbers from 1 to 33. Table 1 is the standard code.

extract/codons.csv    one row for each of the 64 codons, in the order U, C, A, G for each place.
  codon, standard     the codon as RNA, and its meaning in table 1: a one-letter amino acid, or * for stop
  tables_changed      the number of tables in which the codon has another meaning than in table 1
  meanings            the other meanings with their counts, as "W 11". A codon that is an amino acid in some places of a message and
                      a stop in others counts as changed, and "/*" marks it
extract/tables.csv    one row for each table: number, name, the number of codons that differ from table 1, and those codons

Run: python fetch.py            downloads the list, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, and writes nothing
The script needs only the Python standard library. It reads the list as text and does not run it.
"""

import csv
import hashlib
import io
import os
import re
import sys
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://raw.githubusercontent.com/biopython/biopython/master/Bio/Data/CodonTable.py"
FILES = ["codons.csv", "tables.csv"]


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build():
    with urllib.request.urlopen(URL, timeout=60) as r:
        text = r.read().decode("utf-8")
    tabs = {}
    for piece in text.split("register_ncbi_table(\n")[1:]:
        num = int(re.search(r"\bid=(\d+)", piece)[1])
        name = " ".join(re.findall(r'"([^"]*)"', piece.split("alt_name")[0]))
        body = piece[: re.search(r"start_codons=", piece).start()]
        stops = set(re.findall(r"[TCAG]{3}", re.search(r"stop_codons=\[(.*?)\]", piece, re.S)[1]))
        tabs[num] = (name, dict(re.findall(r'"([TCAG]{3})": "(\w)"', body)), stops)
    assert len(tabs) == 27
    order = [a + b + c for a in "TCAG" for b in "TCAG" for c in "TCAG"]

    def meaning(t, c):
        _, amino, stops = tabs[t]
        assert c in amino or c in stops, (t, c)
        return (amino.get(c, "") + "/*" if c in stops else amino[c]) if c in amino else "*"

    std = {c: meaning(1, c) for c in order}
    rows, per = [], []
    for c in order:
        other = Counter(meaning(t, c) for t in tabs if meaning(t, c) != std[c])
        rows.append((c.replace("T", "U"), std[c], sum(other.values()), "; ".join(f"{m} {n}" for m, n in sorted(other.items(), key=lambda x: (-x[1], x[0])))))
    for t in sorted(tabs):
        d = [f"{c.replace('T', 'U')} {meaning(t, c)}" for c in order if meaning(t, c) != std[c]]
        per.append((t, tabs[t][0], len(d), "; ".join(d)))
    return {
        "codons.csv": table(["codon", "standard", "tables_changed", "meanings"], rows),
        "tables.csv": table(["table", "name", "codons_changed", "codons"], per),
    }


def check():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="ascii") as f:
        for line in f:
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    sys.exit(f"{name}: changed")
    print("all extracts agree with SHA256SUMS")


def main():
    if sys.argv[1:] == ["--check"]:
        return check()
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    done = build()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
