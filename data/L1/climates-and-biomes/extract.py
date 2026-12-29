"""Make extract/*.csv and SHA256SUMS from the files that fetch.py keeps.

Run: uv run --no-project --with numpy --with scipy --with pyshp --with shapely python -I extract.py FOLDER

The map of the ecoregions is read at two sets of points: at each weather station, and at the middle of each square of
1 degree. A point takes the biome of the polygon in which it lies. A point in no polygon takes none.
"""

import csv
import hashlib
import io
import os
import sys
import zipfile

import numpy as np
import shapefile
import shapely
from scipy.io import netcdf_file

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
# The 14 biomes of the map, joined into the nine groups of the chapter. Number of the map -> group.
GROUP = {1: 1, 14: 1, 2: 2, 3: 2, 7: 3, 9: 3, 13: 4, 12: 5, 8: 6, 10: 6, 4: 7, 5: 7, 6: 8, 11: 9}
ICE = 99      # the ecoregion "Rock and Ice", which the map counts as tundra; the grid shows it as x
CHOSEN = [("ChangiAirport", "Singapore"), ("Thakhek", ""), ("Hokitika", "New"),
          ("Christchurch", "New"), ("Lauder", "New"), ("Luxor", "Egypt"), ("Kugluktuk", "Canada")]


def table(folder, kind):
    with open(os.path.join(folder, f"wmo_normals_9120_{kind}.csv"), encoding="utf-8", errors="replace") as f:
        return [[x.strip() for x in r] for r in csv.reader(f)][1:]


def biomes_at(path, x, y):
    """The number of the biome at each point (0 for none), by the even-odd rule over all rings of a polygon."""
    z = zipfile.ZipFile(path)
    part = {k: io.BytesIO(z.read("Ecoregions2017." + k)) for k in ("shp", "dbf", "shx")}
    book = shapefile.Reader(encoding="latin1", **part)
    out = np.zeros(len(x), int)
    for i in range(len(book)):
        shape = book.shape(i)
        pts, starts = np.array(shape.points), list(shape.parts) + [len(shape.points)]
        x0, y0, x1, y1 = shape.bbox
        near = np.where((x >= x0) & (x <= x1) & (y >= y0) & (y <= y1))[0]
        count = np.zeros(len(near), int)
        for a, b in zip(starts[:-1], starts[1:]):
            if b - a < 4 or len(near) == 0:
                continue
            ring = pts[a:b]
            (rx0, ry0), (rx1, ry1) = ring.min(0), ring.max(0)
            k = np.where((x[near] >= rx0) & (x[near] <= rx1) & (y[near] >= ry0) & (y[near] <= ry1))[0]
            if len(k):
                polygon = shapely.Polygon(ring)
                shapely.prepare(polygon)
                count[k] += shapely.contains_xy(polygon, x[near[k]], y[near[k]])
        name = book.record(i)
        out[near[count % 2 == 1]] = ICE if name["ECO_NAME"] == "Rock and Ice" else int(name["BIOME_NUM"])
    return out


def write(name, head, rows):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main(folder):
    rain, warm = table(folder, "PRCP"), {(r[2], r[7], r[8]): r for r in table(folder, "TAVG")}
    lat, lon = np.arange(89.5, -90, -1), np.arange(-179.5, 180, 1)
    gx, gy = np.meshgrid(lon, lat)
    sx, sy = np.array([float(r[5]) for r in rain]), np.array([float(r[4]) for r in rain])
    found = biomes_at(os.path.join(folder, "Ecoregions2017.zip"), np.append(sx, gx.ravel()), np.append(sy, gy.ravel()))
    at_station, grid = found[:len(rain)], found[len(rain):].reshape(gx.shape)

    rows = []
    for r, b in zip(rain, at_station):
        t = warm.get((r[2], r[7], r[8]))
        if not t or b not in GROUP or float(r[21]) < 0 or float(t[21]) < -90:
            continue
        rows.append([r[8], r[7].replace("_", " "), r[4], r[5], r[6], f"{float(t[21]):.1f}", f"{float(r[21]):.0f}", b,
                     GROUP[b]])
    write("stations.csv", ["station", "country", "lat", "lon", "height_m", "t_c", "rain_mm", "biome", "group"], rows)

    with open(os.path.join(OUT, "biome-grid.txt"), "w", encoding="utf-8") as f:
        for line in grid:
            f.write("".join("x" if b == ICE else str(GROUP.get(int(b), 0)) for b in line) + "\n")

    f = netcdf_file(os.path.join(folder, "precl.nc"), "r", mmap=False)
    a = np.array(f.variables["precip"][:], float)
    a[(a < 0) | (a > 1000)] = np.nan
    days = [31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    year = sum(a[i] * days[i] for i in range(12))
    la = np.array(f.variables["lat"][:], float)
    rows = []
    for i in range(0, 150, 5):
        q, c = year[i:i + 5], np.cos(np.radians(la[i:i + 5]))[:, None] * np.ones(360)
        ok = np.isfinite(q)
        if ok.sum():
            rows.append([f"{la[i:i + 5].mean():.1f}", int(ok.sum()), round(float((q[ok] * c[ok]).sum() / c[ok].sum()))])
    write("rain-by-latitude.csv", ["lat_mid", "squares", "rain_mm"], rows)

    rows = []
    for name, country in CHOSEN:
        r = next(x for x in rain if x[8].startswith(name) and x[7].startswith(country))
        t = warm[r[2], r[7], r[8]]
        for m in range(12):
            rows.append([name, r[7].replace("_", " "), r[4], r[5], r[6], m + 1, r[9 + m], t[9 + m], "WMO normals"])
    wet, hot = {m: {} for m in range(1, 13)}, {m: {} for m in range(1, 13)}
    for r in csv.reader(open(os.path.join(folder, "dong-hoi-rain.csv"), encoding="utf-8")):
        y, m, v = int(r[5][:4]), int(r[5][4:]), int(r[6])
        if 1991 <= y <= 2020 and v >= -1 and not r[8].strip():       # -1 is a trace of rain, and counts as 0
            wet[m][y] = max(v, 0) / 10
    for r in csv.DictReader(open(os.path.join(folder, "dong-hoi-days.csv"), encoding="utf-8")):
        y, m, _ = (int(x) for x in r["DATE"].split("-"))
        if 1991 <= y <= 2020 and r["TAVG"].strip() and not r["TAVG_ATTRIBUTES"].split(",")[1].strip():
            hot[m].setdefault(y, []).append(int(r["TAVG"]) / 10)
    for m in range(1, 13):
        t = [sum(v) / len(v) for v in hot[m].values() if len(v) >= 20]
        rows.append(["Dong Hoi", "Viet Nam", "17.500", "106.600", "8.0", m, f"{sum(wet[m].values()) / len(wet[m]):.1f}",
                     f"{sum(t) / len(t):.1f}", f"GHCN: rain {len(wet[m])} years, temperature {len(t)} years"])
    head = ["station", "country", "lat", "lon", "height_m", "month", "rain_mm", "t_c", "source"]
    write("chosen-months.csv", head, rows)

    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for name in ("stations.csv", "biome-grid.txt", "rain-by-latitude.csv", "chosen-months.csv"):
            with open(os.path.join(OUT, name), "rb") as g:
                f.write(f"{hashlib.sha256(g.read()).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
