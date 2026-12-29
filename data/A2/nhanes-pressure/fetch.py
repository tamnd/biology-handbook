"""Make the extracts of the data lab "Pressure in a country" of A2, Chapter 10: blood pressure, height and age in a sample of a whole country.

Source: National Health and Nutrition Examination Survey (NHANES), August 2021 to August 2023, National Center for Health
Statistics of the United States (ref nhanes2023bpxo). Three public files: BPXO_L (blood pressure, three readings with an
automatic cuff after five minutes of rest), BMX_L (height), DEMO_L (age, sex, weights, design).

extract/people.csv: one row for each person of 8 years and over with at least one reading. Columns:
sex (F or M, as the survey records it), age in years (80 means 80 or more), height in cm (empty when it was not measured),
systolic and diastolic pressure in mmHg (the mean of the readings), weight (the survey weight WTMEC2YR divided by 1,000:
the thousands of people of the country for whom this person stands), stratum and unit (the design of the sample).
The number of the person in the survey is left out, and the rows are in an order that a random number with a fixed seed gives.
extract/by-age.csv: for each sex and age band the number of people, the mean of each pressure with the weights and without
them, and the points below which 10, 50 and 90 percent of the systolic pressures lie, with the weights.

Nobody may try to find out who a person in these files is. The survey forbids it, and so does this handbook.

Run: python3 -I fetch.py FOLDER
     downloads the three files into FOLDER, an empty folder outside this repository, unless they are there; then writes the
     extracts and SHA256SUMS here. The files are data from outside: never run a file from them.
"""

import csv
import hashlib
import random
import struct
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/"
FILES = ["BPXO_L.xpt", "BMX_L.xpt", "DEMO_L.xpt"]
BANDS = [(8, 12), (13, 17), (18, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 79), (80, 80)]


def number(raw):
    """One number of a SAS transport file (IBM hexadecimal floating point); None for a missing value."""
    raw = raw.ljust(8, b"\0")
    if raw[1:] == b"\0" * 7:
        return 0.0 if raw[0] == 0 else None
    sign = -1 if raw[0] & 0x80 else 1
    return sign * int.from_bytes(raw[1:], "big") / 2**56 * 16.0 ** ((raw[0] & 0x7F) - 64)


def table(path, want):
    """The columns `want` of a SAS transport file, version 5, as a dictionary from the number of the person."""
    data = path.read_bytes()
    at = data.index(b"NAMESTR HEADER RECORD!!!!!!!")
    count = int(data[at + 28 + 6:at + 28 + 10])
    start = data.rindex(b"HEADER RECORD*******", 0, at) + 80
    fields = {}
    for i in range(count):
        block = data[start + 140 * i:start + 140 * (i + 1)]
        length = struct.unpack(">h", block[4:6])[0]
        fields[block[8:16].decode("ascii").strip()] = (struct.unpack(">i", block[84:88])[0], length)
    width = max(p + n for p, n in fields.values())
    begin = data.index(b"OBS     HEADER RECORD!!!!!!!")
    begin = data.rindex(b"HEADER RECORD*******", 0, begin) + 80
    out = {}
    for i in range((len(data) - begin) // width):
        row = data[begin + i * width:begin + (i + 1) * width]
        if not row.strip(b" "):
            continue
        get = {k: number(row[fields[k][0]:fields[k][0] + fields[k][1]]) for k in ["SEQN", *want]}
        out[int(get["SEQN"])] = get
    return out


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def quantile(pairs, share):
    """The value below which `share` of the weight lies."""
    pairs = sorted(pairs)
    goal, seen = share * sum(w for _, w in pairs), 0.0
    for value, w in pairs:
        seen += w
        if seen >= goal:
            return value
    return pairs[-1][0]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    for name in FILES:
        if not (folder / name).exists():
            with urllib.request.urlopen(BASE + name, timeout=120) as answer:
                (folder / name).write_bytes(answer.read())
    demo = table(folder / "DEMO_L.xpt", ["RIAGENDR", "RIDAGEYR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"])
    body = table(folder / "BMX_L.xpt", ["BMXHT"])
    cuff = table(folder / "BPXO_L.xpt", [f"BPXO{k}{i}" for k in ("SY", "DI") for i in (1, 2, 3)])
    people = []
    for key in sorted(cuff):
        sys_, dia = (mean(cuff[key][f"BPXO{k}{i}"] for i in (1, 2, 3)) for k in ("SY", "DI"))
        d = demo[key]
        if sys_ is None or dia is None or not d["WTMEC2YR"]:
            continue
        people.append({"sex": "M" if d["RIAGENDR"] == 1 else "F", "age": int(d["RIDAGEYR"]),
                       "height": body.get(key, {}).get("BMXHT"), "systolic": sys_, "diastolic": dia,
                       "weight": d["WTMEC2YR"] / 1000, "stratum": int(d["SDMVSTRA"]), "unit": int(d["SDMVPSU"])})
    random.Random(1628).shuffle(people)
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    with (out / "people.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sex", "age_years", "height_cm", "systolic_mmHg", "diastolic_mmHg", "weight_thousands", "stratum", "unit"])
        for p in people:
            w.writerow([p["sex"], p["age"], "" if p["height"] is None else f"{p['height']:.1f}", f"{p['systolic']:.1f}",
                        f"{p['diastolic']:.1f}", f"{p['weight']:.3f}", p["stratum"], p["unit"]])
    with (out / "by-age.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sex", "age_from", "age_to", "people", "millions", "systolic", "diastolic", "systolic_no_weights",
                    "diastolic_no_weights", "systolic_p10", "systolic_p50", "systolic_p90"])
        for sex in "FM":
            for lo, hi in BANDS:
                rows = [p for p in people if p["sex"] == sex and lo <= p["age"] <= hi]
                total = sum(p["weight"] for p in rows)
                means = [sum(p[k] * p["weight"] for p in rows) / total for k in ("systolic", "diastolic")]
                plain = [mean(p[k] for p in rows) for k in ("systolic", "diastolic")]
                parts = [quantile([(p["systolic"], p["weight"]) for p in rows], q) for q in (0.1, 0.5, 0.9)]
                w.writerow([sex, lo, hi, len(rows), f"{total / 1000:.1f}", *(f"{v:.1f}" for v in means + plain + parts)])
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path, name in [(folder / n, n) for n in FILES] + [(out / n, f"extract/{n}") for n in ("people.csv", "by-age.csv")]:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    print(f"{len(people)} people")
    return 0


if __name__ == "__main__":
    sys.exit(main())
