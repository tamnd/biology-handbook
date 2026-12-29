"""Download the monthly data on four experimental populations of guppies in Trinidad, and write the extract for the figure
and the table of L1, Chapter 7.

The data set is https://doi.org/10.5281/zenodo.7686144, licence CC0. A row of the extract is one month in one stream:

- `stream`: Caigual, Lower Lalaja, Taylor or Upper Lalaja.
- `month`: the number of the month in the study (month 1 is March 2008).
- `fish_per_m2`: adult females and males per square metre in the month before, corrected for the fish that were missed.
- `recruits_per_female`: new marked fish of this month per adult female of the month before.
- `female_survival`: the share of the females of the month before that are alive in this month.

The two last columns belong to the step from the month before to this month, so the density is that of the month before.
One month in each stream has a gap in the source, and that row is left out.

Run: python3 -I fetch.py FOLDER    downloads the file into FOLDER if it is not there, checks its MD5 sum, and writes the
                                   extract and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library. The file was downloaded on 2026-12-28.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "extract/months.csv"
OUT, SUMS = os.path.join(HERE, NAME), os.path.join(HERE, "SHA256SUMS")
RAW = "DensityDependentGuppyDemographyDRYAD.csv"
RAW_MD5 = "7e164fd0fdae2f887a831dbc7625ac81"
PLACE = f"https://zenodo.org/api/records/7686144/files/{RAW}/content"
STREAMS = {"CA": "Caigual", "LL": "Lower Lalaja", "TY": "Taylor", "UL": "Upper Lalaja"}


def write(folder):
    raw = os.path.join(folder, RAW)
    if not os.path.exists(raw):
        urllib.request.urlretrieve(PLACE, raw)
    with open(raw, "rb") as f:
        if hashlib.md5(f.read()).hexdigest() != RAW_MD5:
            raise SystemExit("The file is not the file of Zenodo.")
    with open(raw, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("stream,month,fish_per_m2,recruits_per_female,female_survival\n")
        for code, name in STREAMS.items():
            own = [r for r in rows if r["STREAM"] == code]
            for before, now in zip(own, own[1:]):
                try:
                    three = [float(before["TOTAL_DENS_HAT"]), float(now["TOT_REC_DENS"]), float(now["F_PHI"])]
                except ValueError:
                    continue
                f.write(f"{name},{now['SAMPLING']}," + ",".join(f"{v:.3f}" for v in three) + "\n")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] != "--check":
        write(sys.argv[1])
    with open(OUT, "rb") as f:
        line = f"{hashlib.sha256(f.read()).hexdigest()}  {NAME}\n"
    if sys.argv[1] == "--check":
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line
        print("The extract is as it was written." if same else "The extract has changed.")
        return 0 if same else 1
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
