"""Download the climate curve of Westerhold and co-workers (2020) from PANGAEA and write the two tables of this data set.

The curve joins measurements of oxygen isotopes in shells of foraminifera that lived on the floor of the deep sea. The
script asks for one file, keeps it in a folder that you name, and does not ask twice for a file that is there. The folder
must be outside the repository. The file is data from outside, and the script reads it only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the download: 2026-12-29.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://doi.pangaea.de/10.1594/PANGAEA.917717?format=textfile"
AGE, BINNED, FINE, LONG = 0, 5, 8, 11  # columns of the source
BIN = 0.1  # million years, the width of a bin of the long table
FILES = ["sixty-six-million-years.csv", "last-million-years.csv"]


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(head)
        writer.writerows(rows)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf8", newline="") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "westerhold2020-s34.txt")
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=120) as answer:
            body = answer.read()
        with open(path, "wb") as f:
            f.write(body)
    with open(path, encoding="utf8") as f:
        text = f.read()
    lines = text[text.index("\n*/\n") + 4:].splitlines()[1:]
    rows = [line.split("\t") for line in lines if line.strip()]
    bins = {}
    for r in rows:
        if r[BINNED]:
            bins.setdefault(int(float(r[AGE]) / BIN + 1e-9), []).append((float(r[BINNED]), float(r[LONG])))
    table = [[f"{(k + 0.5) * BIN:.2f}", f"{sum(a for a, _ in v) / len(v):.3f}", f"{sum(b for _, b in v) / len(v):.3f}", len(v)]
             for k, v in sorted(bins.items())]
    write(FILES[0], ["age_ma", "d18o_mean", "d18o_smooth", "values"], table)
    write(FILES[1], ["age_ka", "d18o_smooth"],
          [[f"{1000 * float(r[AGE]):.0f}", f"{float(r[FINE]):.3f}"] for r in rows if float(r[AGE]) <= 1.0 and r[FINE]])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  extract/{name}\n" for name in FILES)
    return 0


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(name):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    long, late = read(FILES[0]), read(FILES[1])
    print(f"{len(long)} bins from {long[0]['age_ma']} to {long[-1]['age_ma']} million years, {int(sum(r['values'] for r in long))} values")
    for a, b in ((0, 1), (2, 3), (10, 11), (14.5, 16), (25, 26), (32, 33), (34.5, 35.5), (49, 51), (52, 54), (60, 61), (65, 66)):
        v = [r["d18o_mean"] for r in long if a <= r["age_ma"] <= b]
        print(f"  {a:5} to {b:5} million years ago: mean {sum(v) / len(v):.2f} per mil")
    low, high = min(long, key=lambda r: r["d18o_mean"]), max(long, key=lambda r: r["d18o_mean"])
    print(f"  lowest bin {low['d18o_mean']} at {low['age_ma']}, highest bin {high['d18o_mean']} at {high['age_ma']}")
    v = [(r["age_ka"], r["d18o_smooth"]) for r in late]
    peaks = [p for i, p in enumerate(v) if p[1] >= 4.7 and p[1] == max(q[1] for q in v[max(0, i - 15):i + 16])]
    print("  cold peaks, thousand years ago:", ", ".join(f"{a:.0f} ({b:.2f})" for a, b in peaks))
    warm = [p for i, p in enumerate(v) if p[1] <= 3.9 and p[1] == min(q[1] for q in v[max(0, i - 15):i + 16])]
    print("  warm dips, thousand years ago:", ", ".join(f"{a:.0f} ({b:.2f})" for a, b in warm))
    return 0


def main():
    if sys.argv[1:] == ["--summary"]:
        return summary()
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    return download(sys.argv[1])


if __name__ == "__main__":
    sys.exit(main())
