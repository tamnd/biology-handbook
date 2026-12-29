"""Download the table of measles notifications in England and Wales from GOV.UK and write the extract.

The page of the UK Health Security Agency has one row for each year from 1940, with the notifications of measles and
the deaths. The script keeps the years 1940 to 2024. The later years were still provisional on the day of the download.

The page is data from outside. The script reads it only as text.

Run: python3 -I fetch.py   downloads, writes extract/measles-england-wales.csv and SHA256SUMS
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "measles-historic-confirmed-cases-notifications-and-deaths"
URL = f"https://www.gov.uk/government/publications/{PAGE}/{PAGE}"
NAME = "extract/measles-england-wales.csv"


def rows(text):
    for row in re.findall(r"<tr>(.*?)</tr>", text, flags=re.S):
        yield [html.unescape(re.sub(r"<[^>]+>", " ", cell)).strip() for cell in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, flags=re.S)]


def number(cell):
    found = re.match(r"\d[\d,]*", cell)
    return int(found.group().replace(",", ""))


def main():
    request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        text = answer.read().decode("utf8")
    table = [t for t in re.findall(r"<table.*?</table>", text, flags=re.S) if "409,521" in t][0]
    print(next(rows(table)))
    kept = []
    for cells in rows(table):
        if re.match(r"(19[4-9]\d|20[01]\d|202[0-4])\b", cells[0]):
            kept.append([int(cells[0][:4]), number(cells[1]), number(cells[2])])
    kept.sort()
    assert [k[0] for k in kept] == list(range(1940, 2025)), "a year is missing or comes twice"
    path = os.path.join(HERE, NAME)
    with open(path, "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["year", "notifications", "deaths"])
        writer.writerows(kept)
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.write(f"{digest}  {NAME}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
