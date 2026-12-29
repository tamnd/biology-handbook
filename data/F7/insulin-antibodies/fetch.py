"""Write the extract of the data lab "One protein in an atlas" of F7, Chapter 13: the notes of four antibodies against insulin.

Each row is one antibody of the Human Protein Atlas, version 26.0 of 11 November 2026 [@hpa2026]. The values were typed
from two pages, read on 2026-12-29:
  https://www.proteinatlas.org/ENSG00000254647-INS/summary/antibody   source, target, stain and blot notes
  https://www.proteinatlas.org/ENSG00000254647-INS/tissue/pancreas    stain of two kinds of cell in the pancreas
No picture is in this folder. The atlas has the licence CC BY 4.0, and the book sends its readers to the pages.

Run: python fetch.py           writes extract/antibodies.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "antibodies.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["antibody", "host", "made_against", "stain_islet_cells", "stain_other_gland_cells", "stain_score", "stain_against_rna",
        "blot_score", "blot_note"]
ROWS = [
    ["HPA004932", "rabbit", "fragment of 77 residues", "high", "not detected", "enhanced", "high consistency",
     "enhanced", "band of the predicted size with additional bands, in cells made to hold the protein"],
    ["CAB000048", "mouse", "not known", "high", "not detected", "enhanced", "high consistency",
     "uncertain", "single band larger than predicted"],
    ["CAB012098", "rabbit", "synthetic peptide", "high", "not detected", "enhanced", "medium consistency",
     "uncertain", "single band larger than predicted"],
    ["CAB053843", "mouse", "recombinant protein", "high", "not detected", "enhanced", "high consistency",
     "uncertain", "no bands detected"],
]


def text():
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return out.getvalue()


def main():
    body = text()
    line = f"{hashlib.sha256(body.encode()).hexdigest()}  extract/antibodies.csv\n"
    if "--check" in sys.argv:
        with open(OUT, encoding="utf-8") as f, open(SUMS, encoding="utf-8") as g:
            good = f.read() == body and g.read() == line
        print("ok" if good else "the extract differs from the rows")
        return 0 if good else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(body)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print("4 rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
