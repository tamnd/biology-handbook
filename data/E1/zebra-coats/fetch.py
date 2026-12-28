"""Write the extract for the data lab of E1, Chapter 8: flies on seven horses in three cloth coats.

The rows were copied from the file "Study 2 flies and cloth coats.sav" of the S2 File of Caro and co-workers, 2019
(refs/caro2019.yaml, licence CC BY 4.0). Each horse wore a black, a white and a striped coat for 30 minutes each, on a
farm in England, and two observers counted horse flies. This extract keeps the rows with the total of both observers.

`touch` is the number of touches of the coat, `land` the number of landings on the coat, and `land_head` the number of
landings on the bare head, each in 30 minutes. Two things need care, and the column `note` marks them.

1. Snowy wore the black coat twice. The filter of the authors leaves the first trial out, with 1 touch, 5 landings and
   2 landings on the head. The file does not say why. This extract leaves it out too.
2. For Tom in the striped coat the file gives 99 landings on the head for each observer and 99 for their total. A total
   of two counts cannot equal each of them unless both are 0, so 99 is most probably a code for a missing value. This
   extract leaves the cell empty. That reading is ours; the paper does not speak of it.

Run: python fetch.py           writes extract/zebra-coats.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The file was read on 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "zebra-coats.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["horse", "coat", "minutes", "touch", "land", "land_head", "source", "doi", "note"]
DOI = "10.1371/journal.pone.0210831"
TWICE = "The second of two trials; the authors leave the first one out."
CODE = "The file gives 99 for each observer and for their total, so the value is left empty."

COUNTS = {
    "Jessie": [(14, 40, 31), (26, 87, 20), (2, 4, 11)],
    "Snowy": [(24, 74, 18), (3, 28, 16), (1, 1, 3)],
    "Posh": [(16, 46, 33), (31, 79, 51), (4, 11, 16)],
    "Tom": [(27, 64, 24), (14, 21, 14), (2, 2, "")],
    "Rubio": [(29, 82, 22), (38, 121, 38), (3, 6, 16)],
    "Ginge": [(38, 81, 25), (35, 118, 36), (5, 4, 14)],
    "Phoenix": [(44, 77, 47), (23, 121, 48), (2, 10, 17)],
}


def rows():
    for horse, three in COUNTS.items():
        for coat, (touch, land, head) in zip(("black", "white", "striped"), three):
            note = TWICE if (horse, coat) == ("Snowy", "black") else CODE if head == "" else ""
            yield [horse, coat, 30, touch, land, head, "caro2019", DOI, note]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(rows())
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/zebra-coats.csv\n"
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
    print(f"{len(data.splitlines()) - 1} rows in extract/zebra-coats.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
