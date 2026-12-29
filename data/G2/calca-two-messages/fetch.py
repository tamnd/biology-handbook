"""Write the extracts of the data set "One gene, two messages: CALCA" of G2, Chapter 6, and check them.

The input is gene ENSG00000110680 (CALCA) in Ensembl release 116, on the reverse strand of chromosome 11 of the human reference
genome GRCh38, read with the REST service https://rest.ensembl.org on 2026-12-29. Two of its transcripts are used:
  ENST00000331587   the message of the hormone calcitonin: exons 1, 2, 3 and 4
  ENST00000486207   the message of the calcitonin gene-related peptide (CGRP): exons 1, 2, 3, 5 and 6

Places in the gene. Place 1 is the first base of the CGRP message. The gene is written as the coding strand, from 5' to 3'.

extract/parts.csv     one row for each exon of each message.
  message       calcitonin or CGRP
  exon          its number in the gene, from 1 to 6
  start, end    the first and the last place in the gene; length is the number of bases
  coding        the number of its bases that belong to a codon, the stop codon included
extract/proteins.fa   the two proteins, as Ensembl translates them.

Run: python fetch.py            downloads the records, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extracts against SHA256SUMS, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = "https://rest.ensembl.org"
MESSAGES = {"calcitonin": ("ENST00000331587", (1, 2, 3, 4)), "CGRP": ("ENST00000486207", (1, 2, 3, 5, 6))}
FILES = ["parts.csv", "proteins.fa"]


def get(path):
    request = urllib.request.Request(SERVER + path, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as r:
        return json.load(r)


def build():
    top = get(f"/lookup/id/{MESSAGES['CGRP'][0]}?expand=1")["end"]
    rows, proteins = [], ""
    for name, (key, numbers) in MESSAGES.items():
        record = get(f"/lookup/id/{key}?expand=1")
        assert record["strand"] == -1
        exons = sorted((top - e["end"] + 1, top - e["start"] + 1) for e in record["Exon"])
        first = top - record["Translation"]["end"] + 1
        last = top - record["Translation"]["start"] + 1
        for n, (a, b) in zip(numbers, exons, strict=True):
            rows.append((name, n, a, b, b - a + 1, max(0, min(b, last) - max(a, first) + 1)))
        s = get(f"/sequence/id/{key}?type=protein")["seq"]
        assert sum(r[5] for r in rows if r[0] == name) == 3 * len(s) + 3
        proteins += f">{name} {key}, {len(s)} residues\n" + "".join(s[i : i + 60] + "\n" for i in range(0, len(s), 60))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["message", "exon", "start", "end", "length", "coding"])
    w.writerows(rows)
    return {"parts.csv": buf.getvalue().encode("ascii"), "proteins.fa": proteins.encode("ascii")}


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
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    done = build()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
