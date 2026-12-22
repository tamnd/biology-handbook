"""Write the extract for the data lab of C1, Chapter 16: how often a blood stem cell divides, in four mammals.

The rows were typed from Catlin and co-workers, 2011 (refs/catlin2011.yaml), who estimated the replication rate of
the blood stem cell (the haematopoietic stem cell) in the mouse, the cat, a nonhuman primate and the human, all with
comparable methods. The human value comes from the drift with age of two cell families in women; the others come from
earlier labelling and transplant studies that the same paper collects. A number in a paper is a fact, and there is
nothing to download. The paper was opened on 2026-12-22.

Each row has the mean time between two divisions of one blood stem cell, in weeks (`division_weeks`), with the low and
high value where the paper gives a range. `grade` is `estimated`, because every value comes from a model and not from
watching one cell divide.

Run: python fetch.py           writes extract/blood-lineage.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "blood-lineage.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["organism", "common_name", "division_weeks", "low_weeks", "high_weeks", "grade", "source", "doi", "note"]

DOI = "10.1182/blood-2010-08-303537"

ROWS = [
    ["mus-musculus", "mouse", 2.5, "", "", "estimated", "catlin2011", DOI,
     "From labelling and competitive transplant studies that the paper collects."],
    ["felis-catus", "cat", 8.3, "", "", "estimated", "catlin2011", DOI,
     "From competitive transplant studies that the paper collects."],
    ["macaca-mulatta", "rhesus macaque", 25, "", "", "estimated", "catlin2011", DOI,
     "A nonhuman primate; between the cat and the human."],
    ["homo-sapiens", "human", 40, 25, 50, "estimated", "catlin2011", DOI,
     "From the drift with age of maternal and paternal X-chromosome types in the blood of women; agrees with two other methods."],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/blood-lineage.csv\n"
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
    print(f"{len(ROWS)} rows in extract/blood-lineage.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
