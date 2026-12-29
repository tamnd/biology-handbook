"""Download the table of shell temperatures of quail eggs and write the extract.

The table is the file S1 Dataset of an open article (PLoS ONE 10(2): e0117728). It is an .xlsx file: a zip archive with
one XML file for each sheet. The script reads two sheets, "quail egg_temp" and "quail clutch_temp", and writes means.
It keeps the file in a folder that you name, outside the repository, and does not load it twice.

The file is data from outside. The script reads it only as numbers and text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the fits that the chapter uses
The script needs only the Python standard library. Date of the download: 2026-12-29.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = ("https://journals.plos.org/plosone/article/file"
           "?type=supplementary&id=10.1371/journal.pone.0117728.s001")
SOURCE_SHA256 = "0a9b43fb9aa04bceeadd66e3156772d31938b7695888aad187e6de415d6e85cc"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
ROOM = 12.0          # degrees Celsius, the air around the eggs (text of the article)
FILES = ["lone-eggs.csv", "lone-means.csv", "clutches.csv"]


def column(ref):
    """The number of a column, from a cell name such as B12."""
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = 26 * n + ord(ch) - 64
    return n - 1


def sheet(book, name):
    """The rows of one sheet as lists of text."""
    shared = []
    for si in ET.fromstring(book.read("xl/sharedStrings.xml")).findall("m:si", NS):
        shared.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    links = {r.get("Id"): r.get("Target") for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
    for s in ET.fromstring(book.read("xl/workbook.xml")).find("m:sheets", NS):
        if s.get("name") == name:
            target = links[s.get(REL)].lstrip("/")
            path = target if target.startswith("xl/") else "xl/" + target
            break
    else:
        raise ValueError(f"no sheet {name}")
    rows = []
    for row in ET.fromstring(book.read(path)).iter("{%s}row" % NS["m"]):
        cells = {}
        for c in row.findall("m:c", NS):
            v = c.find("m:v", NS)
            if v is not None:
                cells[column(c.get("r"))] = shared[int(v.text)] if c.get("t") == "s" else v.text
        if cells:
            rows.append([cells.get(i, "") for i in range(max(cells) + 1)])
    return rows


def mean(values):
    return sum(values) / len(values)


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf8", newline="") as f:
        return [{k: float(v) if k not in ("arrangement", "position") else v for k, v in r.items()}
                for r in csv.DictReader(f)]


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "pone.0117728.s001.xlsx")
    if not os.path.exists(path):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            body = answer.read()
        with open(path, "wb") as f:
            f.write(body)
    if digest(path) != SOURCE_SHA256:
        print("fetch.py: the file is not the one that the extract was made from", file=sys.stderr)
        return 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with zipfile.ZipFile(path) as book:
        eggs, clutches = sheet(book, "quail egg_temp"), sheet(book, "quail clutch_temp")
    at = {}
    for egg, _area, _point, mass, time, temp in (r[:6] for r in eggs[1:]):
        at.setdefault((int(float(egg)), float(time)), []).append((float(mass), float(temp)))
    rows = [[egg, f"{time:g}", f"{mean([m for m, _ in v]):.2f}", len(v), f"{mean([t for _, t in v]):.2f}"]
            for (egg, time), v in sorted(at.items())]
    write("lone-eggs.csv", ["egg", "time_s", "mass_g", "points", "shell_C"], rows)
    byrank = {}
    for egg in sorted({e for e, _ in at}):
        for rank, time in enumerate(sorted(t for e, t in at if e == egg)):
            byrank.setdefault(rank, []).append((time, mean([t for _, t in at[egg, time]])))
    write("lone-means.csv", ["time_s", "eggs", "shell_C"],
          [[f"{mean([t for t, _ in v]):.1f}", len(v), f"{mean([y for _, y in v]):.2f}"] for v in byrank.values()])
    at = {}
    for _id, clutch, arrangement, position, _egg_point, time, temp in (r[:7] for r in clutches[1:]):
        key = (int(float(clutch)), arrangement_name(arrangement), float(time), position_name(position))
        at.setdefault(key, []).append(float(temp))
    write("clutches.csv", ["clutch", "arrangement", "time_s", "position", "points", "shell_C"],
          [[c, a, f"{t:g}", p, len(v), f"{mean(v):.2f}"] for (c, a, t, p), v in sorted(at.items())])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(os.path.join(HERE, 'extract', n))}  extract/{n}\n" for n in FILES)
    return 0


def arrangement_name(code):
    return {"1": "arranged", "2": "scattered"}.get(code.split(".")[0], code)


def position_name(code):
    return {"1": "outer", "2": "inner"}.get(code.split(".")[0], code)


def fit(points):
    """Slope and start of the straight line of ln(gap) against time, by least squares: (g for each minute, start gap)."""
    xs, ys = [t / 60 for t, _ in points], [math.log(y - ROOM) for _, y in points]
    mx, my = mean(xs), mean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return -slope, math.exp(my - slope * mx)


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(os.path.join(HERE, "extract", name)):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    lone = [(r["time_s"], r["shell_C"]) for r in read("lone-means.csv")]
    print("lone eggs", lone, "g = %.4f per minute, start gap %.2f" % fit(lone))
    eggs = read("lone-eggs.csv")
    each = [fit([(r["time_s"], r["shell_C"]) for r in eggs if r["egg"] == e]) for e in sorted({r["egg"] for r in eggs})]
    print("  %d eggs, g from %.4f to %.4f" % (len(each), min(g for g, _ in each), max(g for g, _ in each)))
    rows = read("clutches.csv")
    for key in sorted({(r["clutch"], r["arrangement"], r["position"]) for r in rows}):
        pts = [(r["time_s"], r["shell_C"]) for r in rows if (r["clutch"], r["arrangement"], r["position"]) == key]
        g, start = fit(pts)
        print("clutch %d %-9s %-5s %2d times, g = %.4f per minute, start gap %.2f, half time %.1f min"
              % (*key, len(pts), g, start, math.log(2) / g))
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
