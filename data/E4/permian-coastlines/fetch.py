"""Write the extract for the map of E4, Chapter 12: where the coastlines of today lay 252 million years ago.

The GPlates Web Service (https://gws.gplates.org) moves the coastlines of today back with the plate model of Merdith and
co-workers, 2021 (refs/merdith2021.yaml). These lines are NOT the shores of the Permian: the sea stood in other places.
They show where the pieces of the present lands lay, and which pieces touched each other.

- `outline`: the number of one closed outline, from 1. An outline smaller than 4 square degrees is left out.
- `lon`, `lat`: a corner of the outline in degrees, 252 million years ago, rounded to 0.1 degree. Corners that lie less
  than 0.25 degrees from a straight line between their neighbours are left out.

The file places.csv holds four places of the chapter, moved by the same service and model.

Run: python fetch.py           asks the service, writes both files, then SHA256SUMS
     python fetch.py FILE      takes the coastlines from a saved answer of the service
     python fetch.py --check   checks the extracts against SHA256SUMS and writes nothing
The script needs only the Python standard library. The service was asked on 2026-12-29.
"""

import csv
import hashlib
import io
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://gws.gplates.org/reconstruct/coastlines/?time=252&model=MERDITH2021&fmt=geojson"
SMALLEST, STEP = 4.0, 0.25

# Read from https://gws.gplates.org/reconstruct/reconstruct_points/ with time=252 and model=MERDITH2021.
PLACES = [
    ("Meishan", "119.7", "31.1", "102.4", "18.8"),
    ("Siberian lavas", "90.0", "68.0", "38.1", "62.7"),
    ("Karoo Basin", "22.2", "-33.0", "-25.2", "-56.9"),
    ("Fremouw Formation, Antarctica", "-172.0", "-85.0", "18.1", "-83.1"),
]


def area(ring):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))) / 2


def thin(pts):
    """The corners of a line that are needed to stay within STEP of it (Douglas and Peucker)."""
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    long = math.hypot(x1 - x0, y1 - y0)
    off = [abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / long if long else math.hypot(x - x0, y - y0) for x, y in pts]
    k = max(range(len(pts)), key=off.__getitem__)
    return [pts[0], pts[-1]] if off[k] < STEP else thin(pts[: k + 1])[:-1] + thin(pts[k:])


def coast(answer):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["outline", "lon", "lat"])
    rings = [[tuple(p[:2]) for p in f["geometry"]["coordinates"][0]] for f in answer["features"]]
    rings = sorted((r for r in rings if area(r) >= SMALLEST), key=area, reverse=True)
    for k, ring in enumerate(rings, 1):
        for x, y in thin(ring):
            out.writerow([k, f"{x:.1f}", f"{y:.1f}"])
    return buf.getvalue()


def places():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["place", "lon_today", "lat_today", "lon", "lat"])
    out.writerows(PLACES)
    return buf.getvalue()


def main():
    names = ["extract/coastlines.csv", "extract/places.csv"]
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")))
        for n in names:
            got = hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest()
            if got != want[n]:
                sys.exit(f"{n}: the checksum differs")
        print("both files match SHA256SUMS")
        return
    if len(sys.argv) > 1:
        answer = json.load(open(sys.argv[1], encoding="utf-8"))
    else:
        answer = json.load(urllib.request.urlopen(URL, timeout=120))
    sums = []
    for n, text in zip(names, (coast(answer), places())):
        with open(os.path.join(HERE, n), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        sums.append(f"{hashlib.sha256(text.encode()).hexdigest()}  {n}\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.writelines(sums)
    print("".join(sums), end="")


if __name__ == "__main__":
    main()
