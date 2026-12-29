"""Get the lengths of single cells of Escherichia coli from birth to division, and write the extract.

The source is the data set of Tanouchi and co-workers, 2017 (refs/tanouchi2017.yaml), on figshare, licence CC0. The
script downloads three archives into a folder that you name, outside this repository, checks their SHA-256 sums, reads
the tables inside them as text, and writes three small tables.

In a table of the source each line is one minute: minute, division flag (1 when the cell has divided), length of the
cell, total fluorescence, mean fluorescence. A cell cycle runs from a line with the flag 1 to the line before the next
flag 1. The first piece of each lineage, before the first flag, is left out, because the birth was not seen.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/ and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library.
"""

import csv
import hashlib
import os
import statistics
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = {
    37: ("https://ndownloader.figshare.com/files/6397368",
         "e6776e989a3be45525ce33ee73dd2c75f8bd7298764c41996191d44fc8209828"),
    27: ("https://ndownloader.figshare.com/files/7235000",
         "e459d39ffb9fc8e1313a6114b79a69f134f08117741ee81a0ece45aac9f0d829"),
    25: ("https://ndownloader.figshare.com/files/6397359",
         "f66539646336a8e1056a01504ecfaa869d5191c861679f820055e88ebfe8f998"),
}
FILES = ["extract/cycles.csv", "extract/ten-groups.csv", "extract/one-cell.csv"]


def place(name):
    return os.path.join(HERE, *name.split("/"))


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def archive(folder, warm):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"{warm}C.zip")
    url, want = SOURCE[warm]
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=120) as answer, open(path, "wb") as f:
            f.write(answer.read())
    if digest(path) != want:
        sys.exit(f"The archive of {warm} degrees is not the file of 2026-12-29.")
    return zipfile.ZipFile(path)


def write(name, head, rows):
    with open(place(name), "w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def extract(folder):
    os.makedirs(place("extract"), exist_ok=True)
    cycles, first = [], []
    for warm in SOURCE:
        z = archive(folder, warm)
        names = sorted(n for n in z.namelist() if n.endswith(".txt") and not n.startswith("__"))
        for number, name in enumerate(names, 1):
            rows = [line.split(",") for line in z.read(name).decode("ascii").split("\n") if line.strip()]
            minute, length = [int(r[0]) for r in rows], [float(r[2]) for r in rows]
            births = [i for i, r in enumerate(rows) if int(r[1]) == 1]
            for cell, (a, b) in enumerate(zip(births, births[1:]), 1):
                cycles.append((warm, number, cell, minute[b] - minute[a], f"{length[a]:.3f}", f"{length[b - 1]:.3f}",
                               f"{length[b]:.3f}"))
                if (warm, number, cell) == (37, 1, 1):
                    first = [(minute[i] - minute[a], f"{length[i]:.3f}") for i in range(a, b)]
    write(FILES[0], ["celsius", "lineage", "cell", "minutes", "birth", "division", "next_birth"], cycles)
    write(FILES[2], ["minute", "length"], first)
    groups = []
    for warm in SOURCE:
        rows = sorted((float(r[4]), float(r[5]), r[3]) for r in cycles if r[0] == warm)
        for k in range(10):
            part = rows[k * len(rows) // 10:(k + 1) * len(rows) // 10]
            groups.append((warm, k + 1, len(part), *(f"{statistics.fmean(r[j] for r in part):.2f}" for j in (0, 1)),
                           f"{statistics.fmean(r[2] for r in part):.1f}"))
    write(FILES[1], ["celsius", "group", "cells", "birth", "division", "minutes"], groups)
    with open(place("SHA256SUMS"), "w", encoding="utf-8") as f:
        f.writelines(f"{digest(place(name))}  {name}\n" for name in FILES)


def summary():
    with open(place("SHA256SUMS"), encoding="utf-8") as f:
        for line in f:
            want, name = line.split()
            if digest(place(name)) != want:
                sys.exit(f"{name} is not the file of SHA256SUMS")
    with open(place(FILES[0]), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for warm in SOURCE:
        part = [r for r in rows if r["celsius"] == str(warm)]
        mean = {k: statistics.fmean(float(r[k]) for r in part) for k in ("birth", "division", "minutes", "next_birth")}
        print(f"{warm} degrees: {len({r['lineage'] for r in part})} lineages, {len(part)} cells, birth"
              f" {mean['birth']:.3f}, division {mean['division']:.3f}, {mean['minutes']:.1f} minutes, factor"
              f" {mean['division'] / mean['birth']:.3f}, share {mean['next_birth'] / mean['division']:.3f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--summary":
        extract(sys.argv[1])
    summary()
