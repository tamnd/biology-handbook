"""Ask the Paleobiology Database for the genera of marine animals of each period, with the finds of each genus.

Part 1. For each of the twelve periods from the Cambrian to the Quaternary, the list of genera with their finds. The
        extract keeps only how many genera have 1, 2, 3 and more finds. It keeps the name of the genus with most finds.
Part 2. For each stage, the genera that enter it, end in it and pass through it, from the diversity service.

A find is one genus in one collection (an "occurrence" of the database). It is not one shell. The script asks for one
answer at a time, waits between two requests, and stops when the server refuses one. It keeps each answer in a folder
that you name, and it does not ask twice for an answer that is there. The folder must be outside the repository.
The answers are data from outside. The script reads them only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the query: 2026-12-28.
"""

import csv
import hashlib
import os
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://paleobiodb.org/data1.2/occs/"
# The start of each period in million years, from the time chart v2026/06.
PERIODS = [("Cambrian", 538.8), ("Ordovician", 486.85), ("Silurian", 443.1), ("Devonian", 419.62),
           ("Carboniferous", 358.86), ("Permian", 298.9), ("Triassic", 251.902), ("Jurassic", 201.4),
           ("Cretaceous", 143.1), ("Paleogene", 66.0), ("Neogene", 23.04), ("Quaternary", 2.58)]
COMMON = {"base_name": "Animalia", "envtype": "marine", "pres": "regular"}
SAMPLES = [1000, 5000, 10000, 20000, 40000]  # sizes of the equal samples
PAUSE = 3  # seconds between two requests
FILES = ["found-times.csv", "periods.csv", "stages.csv"]


def answer(folder, name, service, query):
    """The table of one answer. The service writes some lines about itself before the word Records."""
    path = os.path.join(folder, name + ".csv")
    if not os.path.exists(path):
        time.sleep(PAUSE)
        address = API + service + ".csv?" + urllib.parse.urlencode({**COMMON, **query}) + "&datainfo"
        request = urllib.request.Request(address, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=400) as reply:  # an error of the server stops the script
            body = reply.read()
        with open(path, "wb") as f:
            f.write(body)
    with open(path, encoding="utf8", newline="") as f:
        lines = list(csv.reader(f))
    start = next(i for i, line in enumerate(lines) if line and line[0] == "Records:") + 1
    return [dict(zip(lines[start], line)) for line in lines[start + 1:]]


def expected(times, finds, n):
    """Mean number of genera in n draws, when each find is drawn with the same chance and put back."""
    return sum(genera * (1 - (1 - k / finds) ** n) for k, genera in times.items())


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
        return list(csv.DictReader(f))


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    long_table, short_table = [], []
    for i, (period, start) in enumerate(PERIODS):
        rows = [r for r in answer(folder, period, "taxa", {"interval": period, "rank": "genus",
                                                           "taxon_status": "accepted"}) if r["taxon_rank"] == "genus"]
        times = Counter(int(r["n_occs"]) for r in rows)
        finds = sum(k * v for k, v in times.items())
        most = max(rows, key=lambda r: int(r["n_occs"]))
        long_table += [[period, k, times[k]] for k in sorted(times)]
        end = PERIODS[i + 1][1] if i + 1 < len(PERIODS) else 0
        short_table.append([period, start, end, len(rows), finds, times[1], times[2], most["taxon_name"], most["n_occs"]]
                           + [round(expected(times, finds, n), 1) for n in SAMPLES])
    write("found-times.csv", ["period", "finds_of_a_genus", "genera"], long_table)
    write("periods.csv", ["period", "start_ma", "end_ma", "genera", "finds", "found_once", "found_twice", "most_found",
                          "most_found_finds"] + [f"genera_in_{n}" for n in SAMPLES], short_table)
    rows = answer(folder, "age", "diversity", {"interval": "Phanerozoic", "count": "genera", "time_reso": "age"})
    columns = ["interval_name", "max_ma", "min_ma", "X_Ft", "X_bL", "X_FL", "X_bt", "sampled_in_bin", "n_occs"]
    write("stages.csv", ["stage", "start_ma", "end_ma", "first_here", "last_here", "only_here", "range_through", "found",
                         "finds"], [[r[c] for c in columns] for r in rows[::-1]])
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
    print("period          genera  finds   once  in 10,000 finds")
    for r in read("periods.csv"):
        print(f"{r['period']:14}{r['genera']:>8}{r['finds']:>8}{r['found_once']:>6}{float(r['genera_in_10000']):12.0f}"
              f"   most found: {r['most_found']} {r['most_found_finds']}")
    print("\nstage            My  enter   last  share %")
    for r in read("stages.csv"):
        last, enter = int(r["last_here"]), int(r["last_here"]) + int(r["range_through"])
        if enter:
            print(f"{r['stage']:17}{float(r['start_ma']) - float(r['end_ma']):5.1f}{enter:7}{last:7}{100 * last / enter:9.1f}")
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
