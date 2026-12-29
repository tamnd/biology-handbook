"""Write the extract of the data lab "Read the bands of 1958" of G2, Chapter 3, and check it.

The rows are places and strengths of the bands in Figure 4a of Meselson and Stahl [@meselson1958]: ten photographs of
centrifuge cells in the order of the time, then two mixtures. The bacteria (Escherichia coli B) grew for 14 generations
with heavy nitrogen, 15N, and then with light nitrogen, 14N. The density in each photograph rises to the right.

How the rows were read, on 2026-12-29: the page of the paper was scanned at 300 dots for each inch. Each photograph was
averaged over a third of its height, and the mean darkness was fitted by one to three bell curves of one common width on
a straight background.

extract/bands.csv
  frame         number of the photograph, from the top of the figure
  experiment    number of the experiment in the paper, 1 or 2
  generations   time after the change to light nitrogen, in generations, as printed; two times joined by + are a mixture
  band          light, hybrid or heavy: the band of the paper that this place belongs to
  place_mm      centre of the band on the printed page, in millimetres from the left edge of the photographs
  darkness      height of the fitted bell curve, in steps of grey of the scan (0 to 255)

Three limits of the rows:
  The place is good to about 0.3 millimetres: the photographs do not stand exactly above each other.
  The darkness of a print grows with the amount of DNA, but not in exact proportion. The paper measured the amounts on the
  film with a densitometer and prints curves, not numbers.
  Two bands that overlap, as at 0.3 and 0.7 generations, are held apart by the fit and not by the eye.

Run: python fetch.py           writes extract/bands.csv, then SHA256SUMS
     python fetch.py --check   checks the file against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network. The paper is at https://doi.org/10.1073/pnas.44.7.671.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# (experiment, generations, [(band, place in mm, darkness), ...]), from the top of the figure to the bottom
FRAMES = [
    (1, "0", [("heavy", "27.0", 98)]),
    (1, "0.3", [("hybrid", "24.0", 60), ("heavy", "26.8", 99)]),
    (1, "0.7", [("hybrid", "23.7", 81), ("heavy", "26.9", 25)]),
    (2, "1.0", [("hybrid", "23.6", 143)]),
    (1, "1.1", [("hybrid", "23.5", 114)]),
    (1, "1.5", [("light", "20.2", 23), ("hybrid", "23.5", 58)]),
    (1, "1.9", [("light", "19.8", 56), ("hybrid", "23.4", 54)]),
    (2, "2.5", [("light", "19.6", 153), ("hybrid", "23.5", 99)]),
    (2, "3.0", [("light", "19.6", 127), ("hybrid", "23.6", 54)]),
    (2, "4.1", [("light", "19.4", 131), ("hybrid", "23.6", 27)]),
    (1, "0+1.9", [("light", "19.9", 86), ("hybrid", "23.6", 85), ("heavy", "27.5", 45)]),
    (2, "0+4.1", [("light", "19.8", 43), ("heavy", "27.8", 32)]),
]


def table():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["frame", "experiment", "generations", "band", "place_mm", "darkness"])
    for frame, (experiment, generations, bands) in enumerate(FRAMES, 1):
        for band, place, dark in bands:
            out.writerow([frame, experiment, generations, band, place, dark])
    return buf.getvalue().encode("utf-8")


def main():
    data = table()
    path = os.path.join(HERE, "extract", "bands.csv")
    sums = f"{hashlib.sha256(data).hexdigest()}  extract/bands.csv\n"
    if "--check" in sys.argv[1:]:
        with open(path, "rb") as f, open(SUMS, encoding="utf-8") as g:
            same = f.read() == data and g.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    print(f"{data.count(10) - 1} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
