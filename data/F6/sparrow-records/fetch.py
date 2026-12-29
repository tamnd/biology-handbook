"""Download the records of the Eurasian tree sparrow in Viet Nam in 2023 from GBIF and write the extract.

The script asks the public search of GBIF (https://api.gbif.org/v1/occurrence/search) for the records of Passer montanus
(taxon 5231198) with the country VN and the year 2023, 300 at a time, and waits between two requests. Each record of GBIF
has its own licence. The extract keeps the records under CC0 or CC BY. Of the records under CC BY-NC it keeps only the count.
It holds no name of a person and no exact place.

The answers are data from outside. The script reads them only as JSON text.

Run: python3 -I fetch.py          downloads, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the counts of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.gbif.org/v1/"
QUERY = {"taxonKey": 5231198, "country": "VN", "year": 2023, "limit": 300}
NAMES = {"publicdomain/zero/1.0": "CC0 1.0", "licenses/by/4.0": "CC BY 4.0", "licenses/by-nc/4.0": "CC BY-NC 4.0"}
KEEP = {"CC0 1.0", "CC BY 4.0"}
COLUMNS = ["gbif_id", "date", "province", "count", "basis", "licence", "dataset"]


def ask(path, query):
    address = API + path + "?" + urllib.parse.urlencode(query)
    request = urllib.request.Request(address, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        out = json.load(answer)
    time.sleep(1)
    return out


def licence(address):
    for part, name in NAMES.items():
        if part in address:
            return name
    return address


def write(name, header, rows):
    path = os.path.join(HERE, "extract", name)
    with open(path, "w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    with open(path, "rb") as f:
        return f"{hashlib.sha256(f.read()).hexdigest()}  extract/{name}\n"


def fetch():
    found, start = [], 0
    while True:
        page = ask("occurrence/search", dict(QUERY, offset=start))
        found += page["results"]
        start += QUERY["limit"]
        if page["endOfRecords"]:
            break
    records = {}
    for r in found:
        records[r["key"]] = [r["key"], r.get("eventDate", "")[:10], r.get("stateProvince", ""), r.get("individualCount", ""),
                             r["basisOfRecord"], licence(r["license"]), r["datasetKey"]]
    rows = [records[k] for k in sorted(records)]
    sums = write("records.csv", COLUMNS, [r for r in rows if r[5] in KEEP])
    parts = Counter((r[6], r[5]) for r in rows)
    sets = []
    for key in sorted({k for k, _ in parts}):
        about = ask("dataset/" + key, {})
        for (k, name), n in sorted(parts.items()):
            if k == key:
                sets.append([key, about["title"].strip(), about.get("doi", ""), name, n, "yes" if name in KEEP else "no"])
    sums += write("datasets.csv", ["dataset", "title", "doi", "licence", "records", "in_extract"], sets)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
        f.write(sums)


def count():
    with open(os.path.join(HERE, "extract", "records.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    with open(os.path.join(HERE, "extract", "datasets.csv"), encoding="utf-8", newline="") as f:
        sets = list(csv.DictReader(f))
    print(len(rows), "records in the extract")
    for name in NAMES.values():
        print(name, sum(int(s["records"]) for s in sets if s["licence"] == name), "records found")
    print("by month:", dict(sorted(Counter(r["date"][5:7] for r in rows).items())))
    print("no count of birds:", sum(r["count"] == "" for r in rows))
    print(len({r["province"] for r in rows}), "spellings of a province:", Counter(r["province"] for r in rows).most_common(12))
    print("data sets:", [(s["title"], s["licence"], s["records"]) for s in sets])


if __name__ == "__main__":
    if "--count" not in sys.argv:
        fetch()
    count()
