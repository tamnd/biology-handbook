"""Get the open files behind the climates and biomes of Volume L1, Chapter 2.

Four sources, six files: the climate normals 1991-2020 of the World Meteorological Organization (monthly rain and
monthly mean temperature of weather stations), the rain over land of PREC/L on a grid of 1 degree (long-term mean
1991-2020), the map of the ecoregions of the world of 2017, and the rain and the temperature of the station Dong Hoi
(Viet Nam) from the archives GHCN-Monthly and GHCN-Daily.

The script asks for one file at a time and waits 5 seconds between two. It keeps each file in a folder that you name,
and it does not ask twice for a file that is there. The folder must be outside the repository. The files together have
about 160 MB, and the map has 149 MB of these. They are data from outside: the scripts read them only as tables.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER; then run extract.py (its first lines say how)
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the download: 2026-12-29.
"""

import csv
import hashlib
import os
import statistics
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WMO = ("https://www.ncei.noaa.gov/data/oceans/archive/arc0216/0253808/6.6/data/0-data/"
       "data-composite-primary-parameters/")
GHCN = "https://www.ncei.noaa.gov/data/"
FILES = {
    "wmo_normals_9120_PRCP.csv": WMO + "wmo_normals_9120_PRCP.csv",
    "wmo_normals_9120_TAVG.csv": WMO + "wmo_normals_9120_TAVG.csv",
    "precl.nc": "https://downloads.psl.noaa.gov/Datasets/precl/1.0deg/precip.mon.ltm.1x1.nc",
    "dong-hoi-rain.csv": GHCN + "ghcnm/v4/precipitation/access/VMM00048848.csv",
    "dong-hoi-days.csv": GHCN + "global-historical-climatology-network-daily/access/VMM00048848.csv",
    "Ecoregions2017.zip": "https://storage.googleapis.com/teow2016/Ecoregions2017.zip",
}
PAUSE = 5  # seconds between two files


def download(folder):
    os.makedirs(folder, exist_ok=True)
    for name, address in FILES.items():
        path = os.path.join(folder, name)
        if os.path.exists(path):
            continue
        request = urllib.request.Request(address, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=120) as answer, open(path + ".part", "wb") as out:
            while block := answer.read(1 << 20):
                out.write(block)
        os.rename(path + ".part", path)
        print(name, os.path.getsize(path), "bytes")
        time.sleep(PAUSE)


def summary():
    for line in open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8"):
        digest, name = line.split()
        with open(os.path.join(HERE, name), "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != digest:
                sys.exit(f"{name}: the file is not the one of SHA256SUMS")
    with open(os.path.join(HERE, "extract", "stations.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(len(rows), "stations with rain, temperature and a biome")
    for g in "123456789":
        r = [x for x in rows if x["group"] == g]
        t, p = [float(x["t_c"]) for x in r], [float(x["rain_mm"]) for x in r]
        tenth, tenth_p = (statistics.quantiles(q, n=10, method="inclusive") for q in (t, p))
        print(f"{g}: {len(r)} stations; T {tenth[0]:.1f}, {statistics.median(t):.1f}, {tenth[8]:.1f} C; "
              f"rain {tenth_p[0]:.0f}, {statistics.median(p):.0f}, {tenth_p[8]:.0f} mm (one tenth, half, nine tenths)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    summary() if sys.argv[1] == "--summary" else download(sys.argv[1])
