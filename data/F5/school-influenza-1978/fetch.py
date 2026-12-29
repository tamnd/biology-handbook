"""Download the school influenza table of the R package `outbreaks`, check it, and write the extract.

The table has the boys in bed and the boys in convalescence on 14 days of an outbreak in a boarding school in England,
22 January to 4 February 1978. The script reads the small RData file as bytes, with no R: it looks for the number
vectors with 14 entries, which are the date and the two counts.

The file is data from outside. The script never runs it.

Run: python3 -I fetch.py   downloads, writes extract/school-influenza-1978.csv and SHA256SUMS
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import datetime
import gzip
import hashlib
import os
import struct
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://raw.githubusercontent.com/reconhub/outbreaks/master/data/influenza_england_1978_school.RData"
NAME = "extract/school-influenza-1978.csv"


def vectors(data, length):
    """Every vector of whole numbers (type 13) or real numbers (type 14) with `length` entries, in the order of the file."""
    found = []
    for i in range(len(data) - 8):
        flags, n = struct.unpack(">II", data[i:i + 8])
        if n != length or flags >= 0x1000:
            continue
        if flags & 0xFF == 13:
            found.append([float(x) for x in struct.unpack(f">{n}i", data[i + 8:i + 8 + 4 * n])])
        elif flags & 0xFF == 14:
            found.append(list(struct.unpack(f">{n}d", data[i + 8:i + 8 + 8 * n])))
    return found


def main():
    request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        data = gzip.decompress(answer.read())
    days, bed, convalescent = vectors(data, 14)
    dates = [datetime.date(1970, 1, 1) + datetime.timedelta(days=int(d)) for d in days]
    assert dates[0] == datetime.date(1978, 1, 22) and dates[-1] == datetime.date(1978, 2, 4)
    path = os.path.join(HERE, NAME)
    with open(path, "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["date", "in_bed", "convalescent"])
        for row in zip(dates, bed, convalescent):
            writer.writerow([row[0].isoformat(), int(row[1]), int(row[2])])
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.write(f"{digest}  {NAME}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
