"""The cloudiness of small cultures of Escherichia coli through a day, at nine settings of temperature.

The script downloads one workbook of Zenodo record 19416053 (0.1 % glucose), checks its MD5 sum with the sum that Zenodo
gives, and writes the readings as tables: the time, the temperature that the plate reader logged, and the optical density
at 600 nm in each well. The numbers are as the authors gave them, with no blank subtracted.

The workbook is data from outside. The script reads its XML as text with the standard library, and it runs nothing in it.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
FOLDER must be outside the repository. Date of the download: 2026-12-29.
"""

import csv
import hashlib
import math
import os
import re
import statistics
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = "https://zenodo.org/api/records/19416053/files/Repo0%C2%B71pct.xlsx/content"
MD5 = "d4abd96f8b3cc135eba7f341308baec6"
LARGEST = 5_000_000  # bytes, for the workbook and for each part of it
FILES = ["readings.csv", "blank.csv"]
STEP = 12  # one hour of readings


def cells(xml, words):
    """The rows of one sheet, each as a dictionary from the letters of the column to the value as text."""
    for row in re.findall(r"<row\b[^>]*>(.*?)</row>", xml, re.S):
        found = {}
        for column, rest, body in re.findall(r'<c r="([A-Z]+)\d+"([^>]*)>(.*?)</c>', row, re.S):
            value = re.search(r"<v>(.*?)</v>", body, re.S) or re.search(r"<t[^>]*>(.*?)</t>", body, re.S)
            if value:
                text = value.group(1)
                found[column] = words[int(text)] if 't="s"' in rest else text
        yield found


def number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(head)
        writer.writerows(rows)


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    book = os.path.join(folder, "warmth-0.1.xlsx")
    if not os.path.exists(book):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            body = answer.read(LARGEST + 1)
        with open(book, "wb") as f:
            f.write(body)
    with open(book, "rb") as f:
        if hashlib.md5(f.read()).hexdigest() != MD5:
            print("fetch.py: the workbook does not have the MD5 sum that Zenodo gives", file=sys.stderr)
            return 1
    readings, blank = [], []
    with zipfile.ZipFile(book) as z:
        if any(i.file_size > LARGEST for i in z.infolist()):
            print("fetch.py: a part of the workbook is larger than expected", file=sys.stderr)
            return 1
        parts = {n: z.read(n).decode("utf8") for n in z.namelist() if n.endswith(".xml")}
    words = [re.sub(r"<[^>]*>", "", s).strip() for s in re.findall(r"<si>(.*?)</si>", parts["xl/sharedStrings.xml"], re.S)]
    names = re.findall(r'<sheet name="([^"]*)" sheetId="(\d+)"', parts["xl/workbook.xml"])
    for name, k in names:
        rows = list(cells(parts[f"xl/worksheets/sheet{k}.xml"], words))
        wells = [c for c, v in rows[0].items() if re.fullmatch(r"[A-H]\d+", v or "")]
        spare = [c for c, v in rows[0].items() if "bl" in (v or "").lower()]
        if len(wells) != 8:
            print(f"fetch.py: {name} has {len(wells)} wells and not 8", file=sys.stderr)
            return 1
        for r in rows[1:]:
            minute, warm, od = number(r.get("B")), number(r.get("C")), [number(r.get(c)) for c in wells]
            if minute is None or None in od:
                continue
            setting = name.split("_")[0]
            readings.append([setting, f"{minute:.2f}", "" if warm is None else f"{warm:.1f}"] + [f"{v:.3f}" for v in od])
            blank += [[setting, f"{minute:.2f}", f"{number(r[c]):.3f}"] for c in spare if number(r.get(c)) is not None]
    write("readings.csv", ["setting", "minute", "logged_c"] + [f"well{i}" for i in range(1, 9)], readings)
    write("blank.csv", ["setting", "minute", "od600"], blank)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  extract/{name}\n" for name in FILES)
    return 0


def slope(xs, ys):
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(name):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(os.path.join(HERE, "extract", "blank.csv"), encoding="utf8", newline="") as f:
        blank = [float(r["od600"]) for r in csv.DictReader(f)]
    zero = statistics.median(blank)
    print(f"blank: {len(blank)} readings from {min(blank)} to {max(blank)}, median {zero}")
    with open(os.path.join(HERE, "extract", "readings.csv"), encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for setting in dict.fromkeys(r["setting"] for r in rows):
        held = [r for r in rows if r["setting"] == setting]
        hours = [float(r["minute"]) / 60 for r in held]
        logged = [float(r["logged_c"]) for r in held if r["logged_c"]]
        od = [statistics.median(float(r[f"well{i}"]) for i in range(1, 9)) - zero for r in held]
        ln = [math.log(v) for v in od]
        mu, k = max((slope(hours[i:i + STEP + 1], ln[i:i + STEP + 1]), i) for i in range(len(od) - STEP) if hours[i] < 6)
        print(f"set {setting}: {len(held)} readings, logged {statistics.fmean(logged):.1f} C, first {od[0]:.3f}, largest {max(od):.3f}, last"
              f" {od[-1]:.3f}; steepest hour from {hours[k]:.2f} h, {od[k]:.3f} to {od[k + STEP]:.3f}, rate {mu:.2f}/h,"
              f" doubling time {60 * math.log(2) / mu:.0f} min")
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
