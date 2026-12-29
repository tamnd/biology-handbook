"""Write the extracts of F5, Chapter 13: how far the muskrat had spread around Prague in each year from 1905 to 1927.

The source is the file "06 DS_muskrat_UTM.zip" of Shanafelt, 2023 (refs/shanafelt2023data.yaml, licence CC BY 4.0). The
author drew the outlines again from the printed map of Ulbrich, 1930. The layer `muskrat_pop_range_Project1` holds one
area for each year (1905, then 1907 to 1927), in metres on the ground (UTM zone 33 north, EPSG:25833).

- `extract/areas.csv`: for each year the area in square kilometres, the radius of a circle with the same area in
  kilometres, and `complete`: "yes" where the paper says that the whole border was drawn, "no" where a part of the
  western border may be missing (1916 to 1919 and 1921 to 1926).
- `extract/outlines.csv`: for 1905, 1909, 1911, 1915, 1920 and 1927 the outline with fewer corners (no corner that was
  left out lay more than 2 km from the line that is kept; for the two smallest areas 0.5 km), in kilometres east and
  north of the middle of the area of 1905. `part` counts the separate pieces of one year.

Run: uv run --with numpy --with pyogrio python -I fetch.py <empty folder>   downloads the file, writes the extracts
     python fetch.py --check      checks the extracts against SHA256SUMS, and writes nothing
"""

import csv
import hashlib
import os
import struct
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
FILES = ["extract/areas.csv", "extract/outlines.csv"]
URL = "https://zenodo.org/api/records/8094920/files/06%20DS_muskrat_UTM.zip/content"
MD5 = "17b3d5e39b6eb6ecbf73fe6c2bd7776c"
LAYER = "muskrat_pop_range_Project1"
YEARS = [1905, *range(1907, 1928)]
OPEN_BORDER = {1916, 1917, 1918, 1919, 1921, 1922, 1923, 1924, 1925, 1926}
DRAWN = {1905: 0.5, 1909: 0.5, 1911: 2.0, 1915: 2.0, 1920: 2.0, 1927: 2.0}


def rings(blob, np):
    """The outer rings of a polygon or a group of polygons in the well-known binary form."""
    at = 0

    def read():
        nonlocal at
        e = "<" if blob[at] == 1 else ">"
        kind = struct.unpack_from(e + "I", blob, at + 1)[0]
        at += 5
        base, dim = kind % 1000, 3 if kind // 1000 in (1, 2) else 2
        out = []
        count = struct.unpack_from(e + "I", blob, at)[0]
        at += 4
        if base == 6:
            for _ in range(count):
                out += read()
            return out
        for k in range(count):
            m = struct.unpack_from(e + "I", blob, at)[0]
            at += 4
            pts = np.frombuffer(blob, dtype=e + "f8", count=m * dim, offset=at).reshape(m, dim)[:, :2]
            at += 8 * m * dim
            if k == 0:
                out.append(pts)
        return out

    return read()


def area(p, np):
    x, y = p.T
    return 0.5 * abs(np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)))


def thin(p, tol, np):
    """The rule of Douglas and Peucker on a closed ring, cut at two far corners."""
    def line(q):
        if len(q) < 3:
            return q[:-1]
        d = q[-1] - q[0]
        r = q - q[0]
        size = np.hypot(*d)
        off = np.hypot(*r.T) if size == 0 else np.abs(d[0] * r[:, 1] - d[1] * r[:, 0]) / size
        k = int(off.argmax())
        return q[:1] if off[k] <= tol else np.vstack([line(q[: k + 1]), line(q[k:])])

    far = int(np.hypot(*(p - p[0]).T).argmax())
    return np.vstack([line(p[: far + 1]), line(p[far:])])


def write(folder):
    import numpy as np
    import pyogrio

    path = os.path.join(folder, "muskrat.zip")
    with urllib.request.urlopen(URL) as h, open(path, "wb") as out:
        out.write(h.read())
    with open(path, "rb") as h:
        assert hashlib.md5(h.read()).hexdigest() == MD5, "the file at Zenodo has changed"
    with zipfile.ZipFile(path) as z:
        z.extractall(folder)
    gdb = os.path.join(folder, "DS_muskrat_UTM", "DS_muskrat_UTM.gdb")
    shapes = [rings(g, np) for g in pyogrio.raw.read(gdb, layer=LAYER)[2]]
    assert len(shapes) == len(YEARS)
    parts = {year: [p / 1000 for p in s] for year, s in zip(YEARS, shapes)}
    middle = max(parts[1905], key=lambda p: area(p, np)).mean(axis=0)
    with open(os.path.join(HERE, FILES[0]), "w", newline="") as h:
        out = csv.writer(h, lineterminator="\n")
        out.writerow(["year", "area_km2", "radius_km", "complete"])
        for year in YEARS:
            a = sum(area(p, np) for p in parts[year])
            out.writerow([year, f"{a:.0f}", f"{(a / np.pi) ** 0.5:.1f}", "no" if year in OPEN_BORDER else "yes"])
    with open(os.path.join(HERE, FILES[1]), "w", newline="") as h:
        out = csv.writer(h, lineterminator="\n")
        out.writerow(["year", "part", "east_km", "north_km"])
        for year, tol in DRAWN.items():
            for k, p in enumerate(parts[year], 1):
                for x, y in thin(p, tol, np) - middle:
                    out.writerow([year, k, f"{x:.1f}", f"{y:.1f}"])
    print("middle of 1905, UTM 33 in km:", middle)


def sums():
    for name in FILES:
        with open(os.path.join(HERE, name), "rb") as h:
            yield f"{hashlib.sha256(h.read()).hexdigest()}  {name}\n"


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        with open(SUMS) as h:
            assert h.read() == "".join(sums()), "an extract does not fit SHA256SUMS"
        print("the extracts fit SHA256SUMS")
    else:
        write(sys.argv[1])
        with open(SUMS, "w") as h:
            h.writelines(sums())
