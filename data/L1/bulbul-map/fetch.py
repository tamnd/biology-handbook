"""Ask how many records of birds, and of one bird, GBIF holds in each square of a map, and what climate each square has.

The map goes from 8 to 24 degrees north and from 97 to 110 degrees east: mainland Southeast Asia and its seas. It is cut
into squares with sides of 1 degree. For each square the script writes:
1. the share of the square that is land, from the land polygons of Natural Earth (1:50 million);
2. the number of records of all birds (class Aves) and of the yellow-vented bulbul (Pycnonotus goiavier) in GBIF, with a
   place, with no known fault of the place, from the years 2005 to 2024;
3. for squares with land, the mean temperature of the coldest month and the rain of a mean year at the middle of the
   square, from the climate tables of NASA POWER (January 2001 to December 2025).

The search of GBIF is asked with limit=0, so an answer holds a count and no record. The script asks for one answer at a
time, waits between two requests, and stops when a server refuses one. It keeps each answer in a folder that you name,
and it does not ask twice for an answer that is there. The folder must be outside the repository.

The answers are data from outside. The script reads them only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the query: 2026-12-29.
"""

import csv
import hashlib
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
GBIF = "https://api.gbif.org/v1/occurrence/search"
POWER = "https://power.larc.nasa.gov/api/temporal/climatology/point"
LAND = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_land.geojson"
SOUTH, NORTH, WEST, EAST = 8, 24, 97, 110
BIRDS, BULBUL = 212, 2486144  # keys of GBIF for Aves and for Pycnonotus goiavier
FIXED = [("year", "2005,2024"), ("hasCoordinate", "true"), ("hasGeospatialIssue", "false"), ("limit", 0)]
DEGREE = 111.2  # kilometres in one degree of latitude
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
FINE = 20  # points on each side of a square for the share of land
PAUSE = 1  # seconds between two requests
FILES = ["cells.csv", "coast.csv"]


def get(folder, address, query=()):
    """The answer of a server, kept in a file of the folder."""
    full = address + ("?" + urllib.parse.urlencode(query) if query else "")
    name = os.path.join(folder, hashlib.sha256(full.encode()).hexdigest()[:20] + ".json")
    if not os.path.exists(name):
        time.sleep(PAUSE)
        request = urllib.request.Request(full, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=90) as answer:  # an error of the server stops the script
            body = answer.read()
        with open(name, "wb") as f:
            f.write(body)
    with open(name, encoding="utf8") as f:
        return json.load(f)


def area(south):
    """The area in square kilometres of a square of 1 degree whose southern side is at this latitude."""
    return DEGREE ** 2 * math.cos(math.radians(south + 0.5))


def inside(ring, x, y):
    hit = False
    for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            hit = not hit
    return hit


def cut(ring, axis, limit, sign):
    """The part of a ring on one side of a line (Sutherland and Hodgman)."""
    out = []
    for p, q in zip(ring, ring[1:] + ring[:1]):
        a, b = sign * (p[axis] - limit) >= 0, sign * (q[axis] - limit) >= 0
        if a:
            out.append(p)
        if a != b:
            t = (limit - p[axis]) / (q[axis] - p[axis])
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def rings(land):
    """The outer rings of the land in the window."""
    found = []
    for feature in land["features"]:
        shape = feature["geometry"]
        for polygon in shape["coordinates"] if shape["type"] == "MultiPolygon" else [shape["coordinates"]]:
            ring = [tuple(p[:2]) for p in polygon[0]]
            for axis, limit, sign in ((0, WEST, 1), (0, EAST, -1), (1, SOUTH, 1), (1, NORTH, -1)):
                ring = cut(ring, axis, limit, sign) if ring else ring
            if len(ring) > 3:
                found.append(ring + ring[:1])
    return found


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
    coast = rings(get(folder, LAND))
    write("coast.csv", ["ring", "longitude", "latitude"],
          [[k, round(x, 3), round(y, 3)] for k, ring in enumerate(coast) for x, y in ring])
    rows = []
    for south in range(SOUTH, NORTH):
        for west in range(WEST, EAST):
            points = [(west + (i + 0.5) / FINE, south + (j + 0.5) / FINE) for i in range(FINE) for j in range(FINE)]
            share = sum(any(inside(ring, x, y) for ring in coast) for x, y in points) / FINE ** 2
            place = [("decimalLatitude", f"{south},{south + 1}"), ("decimalLongitude", f"{west},{west + 1}")]
            birds = get(folder, GBIF, [("taxonKey", BIRDS)] + place + FIXED)["count"]
            bulbul = get(folder, GBIF, [("taxonKey", BULBUL)] + place + FIXED)["count"] if birds else 0
            cold = rain = ""
            if share:
                climate = get(folder, POWER, [("parameters", "T2M,PRECTOTCORR"), ("community", "AG"), ("longitude", west + 0.5),
                                              ("latitude", south + 0.5), ("format", "JSON")])["properties"]["parameter"]
                cold = min(climate["T2M"][m] for m in MONTHS)
                rain = round(365 * climate["PRECTOTCORR"]["ANN"])
            rows.append([south, west, round(share, 2), round(area(south)), birds, bulbul, cold, rain])
    write("cells.csv", ["south", "west", "land_share", "area_km2", "bird_records", "bulbul_records", "coldest_month_c",
                        "rain_mm_per_year"], rows)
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
    with open(os.path.join(HERE, "extract", "cells.csv"), encoding="utf8", newline="") as f:
        cells = list(csv.DictReader(f))
    land = [c for c in cells if float(c["land_share"]) >= 0.5]
    seen = [c for c in land if int(c["bulbul_records"])]

    def size(some):
        return sum(int(c["area_km2"]) for c in some)

    print(f"{len(cells)} squares, {len(land)} with at least half land, {size(land)} square kilometres")
    print("records of birds:", sum(int(c["bird_records"]) for c in cells), "of the bulbul:",
          sum(int(c["bulbul_records"]) for c in cells), "on land squares:", sum(int(c["bird_records"]) for c in land),
          sum(int(c["bulbul_records"]) for c in land))
    print(f"bulbul recorded in {len(seen)} land squares, {size(seen)} square kilometres")
    for low, high in ((0, 0), (1, 99), (100, 999), (1000, 9999), (10000, 10 ** 9)):
        some = [c for c in land if low <= int(c["bird_records"]) <= high]
        print(f"  {low:6} to {high:10} records of birds: {len(some):3} squares, with the bulbul {sum(c in seen for c in some)}")
    for part in ("cold", "rain"):
        key = "coldest_month_c" if part == "cold" else "rain_mm_per_year"
        values = sorted(float(c[key]) for c in seen)
        print(part, "of the squares with the bulbul:", values[0], "to", values[-1], "all land:",
              min(float(c[key]) for c in land), max(float(c[key]) for c in land))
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
