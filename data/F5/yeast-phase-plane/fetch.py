"""Get the paths of twelve mixed yeast cultures through the phase plane, from Figure S2 of Sanchez and Gore (2013).

The figure is a vector drawing under CC BY. Each arrow is one day of one culture. The script downloads the drawing into
a folder that you name, outside this repository, checks its SHA-256 sum, reads the two ends of each arrow as they stand
in the file (raw/arrows.csv, in points of the page), and turns them into a density and a frequency with the marks of
the two axes (extract/paths.csv).

The drawing is data from outside. The script reads it only as text and never runs it.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes raw/, extract/ and SHA256SUMS
     python3 -I fetch.py --extract  downloads nothing, writes extract/ and SHA256SUMS from raw/arrows.csv
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.1001547.s002"
SHA256 = "50601e8bda44b81ba533d273ef9d5e55853c400705552763b98810e9d7f83a5b"
FILES = ["raw/arrows.csv", "extract/paths.csv"]
CULTURES, STEPS = 6, 13
# The marks of the axes on the page, in points: density 0 and 80,000 cells per microlitre, frequency 0 and 1.
LEFT, RIGHT, FOOT, TOP = 64.0508, 393.137, 216.336, 29.125


def place(name):
    return os.path.join(HERE, *name.split("/"))


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parts(lines):
    """The filled and stroked shapes of the drawing: how it is painted, the colour, the list of its outlines."""
    colour, shape = "", []
    for line in lines:
        words = line.split()
        if not words:
            continue
        if "cmyk" in words:
            colour = words[0]
            continue
        try:
            numbers = [float(w) for w in words[:-1]]
        except ValueError:
            continue
        last = words[-1]
        if last == "mo":
            shape.append([tuple(numbers)])
        elif last in ("li", "cv") and shape:
            shape[-1].append(tuple(numbers[-2:]))
        elif last in ("f", "ef", "@", "s", "np"):
            yield last, colour, shape
            shape = []
        elif last == "clp":
            shape = []


def download(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "figure-s2.eps")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=120) as answer, open(path, "wb") as f:
            f.write(answer.read())
    if digest(path) != SHA256:
        sys.exit("The drawing is not the file of 2026-12-29.")
    with open(path, encoding="latin-1") as f:
        lines = f.read().split("%%EndPageSetup", 1)[1].split("%%Trailer", 1)[0].splitlines()
    arrows, start = {"sudden": [], "slow": []}, None
    for how, colour, shape in parts(lines):
        if how == "@" and len(shape) == 1 and len(shape[0]) == 2:
            if len(arrows["slow"]) == CULTURES * STEPS and len(arrows["sudden"]) == CULTURES * STEPS:
                break
            start = shape[0][0]
        elif how == "ef" and len(shape) == 1 and len(shape[0]) == 15:
            # The head of an arrow has 15 corners, and the tip is corner 13. A day with a tiny step has no line.
            arrows["slow" if colour.startswith(".516") else "sudden"].append((start, shape[0][13]))
            start = None
    with open(place("raw/arrows.csv"), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["set", "culture", "step", "x_start", "y_start", "x_tip", "y_tip"])
        for name, found in arrows.items():
            if len(found) != CULTURES * STEPS:
                sys.exit(f"{len(found)} arrows in the set {name}")
            for i, (a, b) in enumerate(found):
                out.writerow([name, i % CULTURES + 1, i // CULTURES + 1, *(a or ("", "")), *b])


def extract():
    rows, tips = [], {}
    with open(place("raw/arrows.csv"), encoding="utf8") as f:
        for r in csv.DictReader(f):
            name, culture, step = r["set"], int(r["culture"]), int(r["step"])
            a = (float(r["x_start"]), float(r["y_start"])) if r["x_start"] else None
            b = (float(r["x_tip"]), float(r["y_tip"]))
            before = tips.get((name, culture))
            if a and before and max(abs(a[0] - before[0]), abs(a[1] - before[1])) > 0.05:
                sys.exit(f"The path of culture {culture} ({name}) breaks at step {step}.")
            tips[name, culture] = b
            for day, p in [(0, a)] * (step == 1) + [(step, b)]:
                density = (p[0] - LEFT) / (RIGHT - LEFT) * 80000
                share = (FOOT - p[1]) / (FOOT - TOP)
                seen = density >= 25
                rows.append((name, culture, day, round(density, -1) if seen else 0, f"{share:.3f}" if seen else ""))
    rows.sort(key=lambda r: (r[0] != "sudden", r[1], r[2]))
    with open(place("extract/paths.csv"), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["set", "culture", "day", "density", "makers"])
        out.writerows((n, c, d, int(x), y) for n, c, d, x, y in rows)
    with open(place("SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(place(name))}  {name}\n" for name in FILES)


def summary():
    with open(place("SHA256SUMS"), encoding="utf8") as f:
        for line in f:
            want, name = line.split()
            if digest(place(name)) != want:
                sys.exit(f"{name} is not the file of SHA256SUMS")
    with open(place("extract/paths.csv"), encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    for name in ("sudden", "slow"):
        first = [int(r["density"]) for r in rows if r["set"] == name and r["day"] == "0"]
        last = [int(r["density"]) for r in rows if r["set"] == name and r["day"] == str(STEPS)]
        print(f"{name}: {len(first)} cultures start at {min(first)} to {max(first)} cells per microlitre;"
              f" on day {STEPS} they have {sorted(last)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--summary":
        summary()
    else:
        if sys.argv[1] != "--extract":
            download(sys.argv[1])
        extract()
        summary()
