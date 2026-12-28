"""Ask GBIF about the records of two squares around two towns, and about the days on which one butterfly is recorded.

Part 1. A square has sides of 0.2 degrees. One lies around the centre of Ho Chi Minh City (Viet Nam), one around the
centre of Bristol (United Kingdom). For each the script writes the number of records by year, by kind, by licence, by
picture or sound, and by the stated error of the position.
Part 2. The records of the orange-tip butterfly (Anthocharis cardamines) in the United Kingdom, by day of the year.

Each request goes to the open occurrence search with limit=0, so the answer holds counts and no record. The script asks
for one answer at a time, waits between two requests, and stops when the server refuses one. It keeps each answer in a
folder that you name, and it does not ask twice for an answer that is there. The folder must be outside the repository.

The answers are data from outside. The script reads them only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the query: 2026-12-28.
"""

import calendar
import csv
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.gbif.org/v1/"
SEARCH = "occurrence/search"
PLACES = {
    "ho_chi_minh_city": [("decimalLatitude", "10.7,10.9"), ("decimalLongitude", "106.6,106.8")],
    "bristol": [("decimalLatitude", "51.4,51.6"), ("decimalLongitude", "-2.7,-2.5")],
}
BUTTERFLY = [("country", "GB"), ("taxonKey", "1919712")]  # Anthocharis cardamines in the taxonomy of GBIF
PAUSE = 2  # seconds between two requests
PAGE = 1000  # values of a facet in one answer
ERRORS = [(10, "up to 10 m"), (100, "over 10 m, up to 100 m"), (1000, "over 100 m, up to 1 km"),
          (10000, "over 1 km, up to 10 km"), (float("inf"), "over 10 km")]
LICENCES = {
    "http://creativecommons.org/publicdomain/zero/1.0/legalcode": "CC0 1.0",
    "http://creativecommons.org/licenses/by/4.0/legalcode": "CC BY 4.0",
    "http://creativecommons.org/licenses/by-nc/4.0/legalcode": "CC BY-NC 4.0",
}
FILES = ["parts.csv", "years.csv", "orange-tip-days.csv", "datasets.csv"]


class Archive:
    """The answers of the server, one file for each address."""

    def __init__(self, folder):
        self.folder = folder
        os.makedirs(folder, exist_ok=True)

    def get(self, query, path=SEARCH):
        address = API + path + ("?" + urllib.parse.urlencode(query) if query else "")
        name = os.path.join(self.folder, hashlib.sha256(address.encode()).hexdigest()[:20] + ".json")
        if not os.path.exists(name):
            time.sleep(PAUSE)
            request = urllib.request.Request(address, headers={"User-Agent": "data-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=60) as answer:  # an error of the server stops the script
                body = answer.read()
            with open(name, "wb") as f:
                f.write(body)
            with open(os.path.join(self.folder, "addresses.txt"), "a", encoding="utf8") as f:
                f.write(f"{os.path.basename(name)}  {address}\n")
        with open(name, encoding="utf8") as f:
            return json.load(f)

    def count(self, query):
        return self.get(query + [("limit", 0)])["count"]

    def facet(self, query, field):
        """The number of records of the query, and the number for each value of the field."""
        values, offset = {}, 0
        while True:
            answer = self.get(query + [("limit", 0), ("facet", field), ("facetLimit", PAGE), ("facetOffset", offset)])
            page = answer["facets"][0]["counts"] if answer["facets"] else []
            values.update((item["name"], item["count"]) for item in page)
            if len(page) < PAGE:
                return answer["count"], values
            offset += PAGE


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(head)
        writer.writerows(rows)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parts(archive, square):
    """The counts of one square, as a table with the part of the record and its value as the key."""
    found = {}
    total, kinds = archive.facet(square, "basisOfRecord")
    found["all", "all"] = total
    for value, n in kinds.items():
        found["kind", value.lower().replace("_", " ")] = n
    for value, n in archive.facet(square, "license")[1].items():
        found["licence", value] = n
    found["evidence", "picture or sound"] = archive.count(square + [("mediaType", "StillImage"), ("mediaType", "Sound")])
    stated = dict.fromkeys((name for _, name in ERRORS), 0)
    for value, n in archive.facet(square, "coordinateUncertaintyInMeters")[1].items():
        stated[next(name for limit, name in ERRORS if float(value) <= limit)] += n
    for name, n in stated.items():
        found["error of position", name] = n
    found["error of position", "not stated"] = total - sum(stated.values())
    found["group", "birds"] = archive.count(square + [("taxonKey", 212)])
    found["group", "insects"] = archive.count(square + [("taxonKey", 216)])
    found["group", "plants"] = archive.count(square + [("taxonKey", 6)])
    found["date", "1 January"] = archive.count(square + [("month", 1), ("day", 1)])
    found["date", "31 December"] = archive.count(square + [("month", 12), ("day", 31)])
    return found


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    archive = Archive(folder)
    tables = [parts(archive, square) for square in PLACES.values()]
    keys = list(dict.fromkeys(key for table in tables for key in table))
    order = [k[0] for k in keys]
    keys.sort(key=lambda k: order.index(k[0]))
    write("parts.csv", ["part", "value"] + list(PLACES), [list(k) + [t.get(k, 0) for t in tables] for k in keys])

    years = [archive.facet(square, "year") for square in PLACES.values()]
    named = sorted({int(y) for _, found in years for y in found})
    rows = [[y] + [found.get(str(y), 0) for _, found in years] for y in named]
    rows.append(["no year"] + [total - sum(found.values()) for total, found in years])
    write("years.csv", ["year"] + list(PLACES), rows)

    rows, total = [], archive.count(BUTTERFLY)
    for month in range(1, 13):
        all_days, days = archive.facet(BUTTERFLY + [("month", month)], "day")
        rows += [[month, day, days.get(str(day), 0)] for day in range(1, calendar.monthrange(2024, month)[1] + 1)]
        rows.append([month, "no day", all_days - sum(days.values())])
    rows.append(["no month", "no day", total - sum(r[2] for r in rows)])
    write("orange-tip-days.csv", ["month", "day", "records"], rows)

    held = [archive.facet(query, "datasetKey")[1] for query in list(PLACES.values()) + [BUTTERFLY]]
    rows = []
    for key in {key for found in held for key in found}:
        about = archive.get([], "dataset/" + key)
        title = " ".join(about["title"].split()).replace(chr(0x2013), "-").replace(chr(0x2014), "-")
        rows.append([key, title, about.get("doi", ""), LICENCES[about["license"]]] + [f.get(key, 0) for f in held])
    rows.sort(key=lambda row: (-sum(row[4:]), row[0]))
    write("datasets.csv", ["dataset_key", "title", "doi", "licence"] + list(PLACES) + ["orange_tip"], rows)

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
    rows = read("parts.csv")
    for r in rows:
        print(f"  {r['part']:18} {r['value']:26}" + "".join(
            f" {int(r[p]):8} {100 * int(r[p]) / int(rows[0][p]):6.2f} %" for p in PLACES))
    years = read("years.csv")
    for p in PLACES:
        dated = [(int(r["year"]), int(r[p])) for r in years if r["year"] != "no year"]
        print(f"{p}: first year {min(y for y, n in dated if n)}, {sum(n for y, n in dated if y < 2000)} before 2000,"
              f" {sum(n for y, n in dated if y >= 2016)} from 2016 on, no year {years[-1][p]}")
    sets = read("datasets.csv")
    for column in list(PLACES) + ["orange_tip"]:
        print(f"{column}: {sum(int(r[column]) > 0 for r in sets)} data sets")
    print(f"together {len(sets)} data sets")
    for r in sets[:6]:
        print("  ", r["title"], r["doi"], r["licence"], *[r[c] for c in list(PLACES) + ["orange_tip"]])
    days = read("orange-tip-days.csv")
    print("orange-tip:", sum(int(r["records"]) for r in days), "records")
    for month in [str(m) for m in range(1, 13)] + ["no month"]:
        held = [r for r in days if r["month"] == month]
        top = max(held, key=lambda r: int(r["records"]))
        print(f"  month {month:8} {sum(int(r['records']) for r in held):7} records, most on day {top['day']}: {top['records']}")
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
