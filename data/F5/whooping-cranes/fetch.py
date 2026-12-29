"""Get the winter counts of the whooping cranes of Aransas from the draft recovery plan of 2005, and write the extract.

The source is Table 1 of a report of the Canadian Wildlife Service and the U.S. Fish and Wildlife Service. The script
downloads the report into a folder that you name, outside this repository, checks its SHA-256 sum, turns it into text
with the program pdftotext (poppler), cuts out Table 1 as raw/table-1.txt, and writes extract/aransas.csv.

The report is data from outside. The script reads it only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes raw/, extract/ and SHA256SUMS
     python3 -I fetch.py --extract  downloads nothing, writes extract/ and SHA256SUMS from raw/table-1.txt
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.govinfo.gov/content/pkg/GOVPUB-I49-PURL-LPS72138/pdf/GOVPUB-I49-PURL-LPS72138.pdf"
SHA256 = "b963da55365616e6e16a96628e1b43ec6547d8aa76371ff64d650cfb3b53e1d3"
FILES = ["raw/table-1.txt", "extract/aransas.csv"]
ROW = re.compile(r"\s+(\d{4})-(\d\d)\s+(\d+)(?:\((\d+)\))?\s+(\d+)(?:\((\d+)\))?(?=\s)")


def place(name):
    return os.path.join(HERE, *name.split("/"))


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    os.makedirs(folder, exist_ok=True)
    pdf = os.path.join(folder, "recovery-plan-2005.pdf")
    if not os.path.exists(pdf):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=120) as answer, open(pdf, "wb") as f:
            f.write(answer.read())
    if digest(pdf) != SHA256:
        sys.exit("The report is not the file of 2026-12-29.")
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], check=True, capture_output=True).stdout.decode("utf8", "replace")
    lines = text.splitlines()
    start = max(i for i, line in enumerate(lines) if line.startswith("Table 1. Whooping crane peak winter numbers"))
    end = next(i for i in range(start, len(lines)) if "Number of birds present on December 31" in lines[i])
    with open(place("raw/table-1.txt"), "w", encoding="utf8") as f:
        f.write("\n".join(line.replace("\f", "") for line in lines[start:end + 1]) + "\n")


def extract():
    rows = []
    with open(place("raw/table-1.txt"), encoding="utf8") as f:
        for line in f:
            m = ROW.match(line)
            if m:
                adults, young = int(m[3]), int(m[5])
                adjusted = "yes" if m[4] or m[6] else "no"
                rows.append((int(m[1]), adults, young, adults + young, adjusted))
    if [r[0] for r in rows] != list(range(1938, 2004)):
        sys.exit("A winter is missing.")
    with open(place("extract/aransas.csv"), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["winter", "adults", "young", "total", "adjusted"])
        out.writerows(rows)
    with open(place("SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(place(name))}  {name}\n" for name in FILES)


def summary():
    with open(place("SHA256SUMS"), encoding="utf8") as f:
        for line in f:
            want, name = line.split()
            if digest(place(name)) != want:
                sys.exit(f"{name} is not the file of SHA256SUMS")
    with open(place("extract/aransas.csv"), encoding="utf8") as f:
        total = {int(r["winter"]): int(r["total"]) for r in csv.DictReader(f)}
    steps = [total[y + 1] / total[y] for y in range(1938, 2003)]
    print(f"{len(total)} winters, {total[1938]} birds in 1938, {total[1941]} in 1941, {total[2003]} in 2003")
    print(f"mean factor from 1941 to 2003: {(total[2003] / total[1941]) ** (1 / 62):.4f}")
    print(f"factor of one year: from {min(steps):.2f} to {max(steps):.2f}; {sum(s > 1 for s in steps)} rises,"
          f" {sum(s < 1 for s in steps)} falls, {sum(s == 1 for s in steps)} with no change")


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
