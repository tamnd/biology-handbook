"""Ask the Paleobiology Database how many genera of marine animals it holds for each interval of the Paleozoic.

Part 1. All animals (Metazoa), by stage, from the Cambrian to the Carboniferous.
Part 2. Twelve groups, by epoch, from the Cambrian to the Devonian.

Each request goes to the open diversity service. The answer is a table of counts of genera and holds no place of a find.
The script asks for one answer at a time, waits between two requests, and stops when the server refuses one. It keeps
each answer in a folder that you name, and it does not ask twice for an answer that is there. The folder must be outside
the repository. The answers are data from outside. The script reads them only as text.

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

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://paleobiodb.org/data1.2/occs/diversity.csv"
GROUPS = ["Metazoa", "Trilobita", "Brachiopoda", "Cephalopoda", "Crinoidea", "Cnidaria", "Bryozoa", "Graptolithina",
          "Gastropoda", "Bivalvia", "Stromatoporoidea", "Vertebrata"]
PAUSE = 2  # seconds between two requests
FILES = ["stages.csv", "epochs.csv"]
COUNTS = ["X_Ft", "X_bL", "X_FL", "X_bt", "sampled_in_bin", "n_occs"]
NAMES = ["first_here", "last_here", "only_here", "range_through", "found", "occurrences"]


def address(group, last, step):
    return API + "?" + urllib.parse.urlencode(
        {"count": "genera", "pres": "regular", "envtype": "marine", "base_name": group,
         "interval": "Cambrian," + last, "time_reso": step}, safe=",")


def answer(folder, group, last, step):
    name = os.path.join(folder, f"{step}-{group}.csv")
    if not os.path.exists(name):
        time.sleep(PAUSE)
        request = urllib.request.Request(address(group, last, step), headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=90) as reply:  # an error of the server stops the script
            body = reply.read()
        with open(name, "wb") as f:
            f.write(body)
    with open(name, encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))[::-1]  # the oldest interval first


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
    rows = [[r["interval_name"], r["max_ma"], r["min_ma"]] + [r[c] for c in COUNTS]
            for r in answer(folder, "Metazoa", "Carboniferous", "stage")]
    write("stages.csv", ["stage", "start_ma", "end_ma"] + NAMES, rows)
    rows = [[g, r["interval_name"], r["max_ma"], r["min_ma"], r["sampled_in_bin"], r["n_occs"]]
            for g in GROUPS for r in answer(folder, g, "Devonian", "epoch")]
    write("epochs.csv", ["group", "epoch", "start_ma", "end_ma", "found", "occurrences"], rows)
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
    print("stage            My  enter   last  share %   % per My")
    for r in read("stages.csv"):
        long = float(r["start_ma"]) - float(r["end_ma"])
        last, enter = int(r["last_here"]), int(r["last_here"]) + int(r["range_through"])
        if enter:
            print(f"{r['stage']:14}{long:5.1f}{enter:7}{last:7}{100 * last / enter:9.1f}{100 * last / enter / long:11.1f}")
    rows = read("epochs.csv")
    epochs = list(dict.fromkeys(r["epoch"] for r in rows))
    print("\ngenera found, by epoch:", ", ".join(epochs))
    for g in GROUPS:
        held = {r["epoch"]: r["found"] for r in rows if r["group"] == g}
        print(f"{g:18}" + "".join(f"{held.get(e, '-'):>7}" for e in epochs))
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
