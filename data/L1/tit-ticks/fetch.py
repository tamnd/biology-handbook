"""Get the counts of ticks on great tits of Rollins and others (2021) from Zenodo and write the extract.

The raw file is TickData_072019.csv of the record 10.5061/dryad.v41ns1rtz (CC0 1.0). The script asks for one file, once,
and puts it into a folder that you name. The folder must be new, empty and outside the repository. The file is data from
outside. The script reads it only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the download: 2026-12-29.
"""

import collections
import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = "https://zenodo.org/api/records/4328390/files/TickData_072019.csv/content"
RAW = "TickData_072019.csv"
FILES = ["ticks-per-bird.csv", "birds-by-ticks.csv"]
SEX = {"1": "female", "2": "male"}


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(head)
        writer.writerows(rows)


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, RAW)
    if not os.path.exists(path):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=60) as answer:  # an error of the server stops the script
            body = answer.read()
        with open(path, "wb") as f:
            f.write(body)
    seen, rows = set(), []
    with open(path, encoding="utf8", newline="") as f:
        for r in csv.DictReader(f, delimiter=";"):
            bird = (r["TickYear"], r["RingNumber"])
            if r["RingNumber"] in ("", "NA") or r["NumberTicks"] in ("", "NA") or bird in seen:
                continue  # a plot with no bird, a bird with no count, or a second catch in the same year
            seen.add(bird)
            rows.append([int(r["TickYear"]), SEX.get(r["SexConclusion"], ""), int(r["NumberTicks"])])
    rows.sort()
    write("ticks-per-bird.csv", ["year", "sex", "ticks"], rows)
    table = collections.Counter((year, ticks) for year, _, ticks in rows)
    write("birds-by-ticks.csv", ["year", "ticks", "birds"], [[y, t, n] for (y, t), n in sorted(table.items())])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(os.path.join(HERE, 'extract', name))}  extract/{name}\n" for name in FILES)
    print(f"raw file {digest(path)}")
    return 0


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(os.path.join(HERE, "extract", name)):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(os.path.join(HERE, "extract", "ticks-per-bird.csv"), encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for year in ("2017", "2018", "2019"):
        x = sorted((int(r["ticks"]) for r in rows if r["year"] == year), reverse=True)
        n, total = len(x), sum(x)
        mean = total / n
        var = sum((v - mean) ** 2 for v in x) / (n - 1)
        fifth = round(n / 5)
        print(f"{year}: {n} birds, {total} ticks, mean {mean:.2f}, variance {var:.1f}, variance/mean {var / mean:.1f},"
              f" {x.count(0)} birds with none (random throws: {n * math.exp(-mean):.0f}), most on one bird {x[0]},"
              f" the {fifth} birds with most carry {sum(x[:fifth])} = {100 * sum(x[:fifth]) / total:.0f} %")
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
