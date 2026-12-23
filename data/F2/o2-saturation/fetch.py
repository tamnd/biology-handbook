"""Write the extract of the data lab "Read the oxygen-haemoglobin curve" of F2, Chapter 9, and check it.

The rows are the oxygen saturation of human blood, how full the haemoglobin is of oxygen, at a set of oxygen partial
pressures. Each saturation is computed from the simple dissociation equation of Severinghaus [@severinghaus1979]:

    S = 100 / ( 23400 / (P^3 + 150 P) + 1 )

with P the oxygen partial pressure in mmHg and S the saturation as a percentage. The equation reproduces the measured
oxygen-haemoglobin dissociation curve of normal human blood at body heat, pH 7.4. It is not a table copied from a paper:
every row here is computed from the equation with a short script.

Columns:
  po2_mmhg       oxygen partial pressure in millimetres of mercury
  po2_kpa        the same partial pressure in kilopascals (1 mmHg = 0.1333224 kPa), to 0.01 kPa
  so2_percent    oxygen saturation of haemoglobin from the equation, to 0.1 per cent
  source         the reference key of the equation
  doi            the page of that reference

The curve is S-shaped. At a sea-level alveolar partial pressure near 100 mmHg (about 13.3 kPa) the blood is almost full,
about 98 per cent. On the summit of Everest the alveolar partial pressure falls near 30 mmHg (about 4 kPa) and the
saturation drops steeply. The partial pressure that half-fills the haemoglobin, P50, is near 26.8 mmHg.

Run: python fetch.py           writes extract/o2-saturation.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The equation is from the reference below.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "o2-saturation.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["po2_mmhg", "po2_kpa", "so2_percent", "source", "doi"]

SRC = "severinghaus1979"
DOI = "10.1152/jappl.1979.46.3.599"

MMHG_PER_KPA = 0.1333224  # 1 mmHg in kPa

# The oxygen partial pressures of the table, in mmHg. A dense sweep for the curve, plus P50 at 26.8 mmHg.
PO2_MMHG = [5, 10, 15, 20, 26.8, 30, 35, 40, 45, 50, 55, 60, 70, 80, 90, 100, 110, 120]


def saturation(p_mmhg):
    """Oxygen saturation (per cent) from the Severinghaus 1979 dissociation equation, P in mmHg."""
    return 100.0 / (23400.0 / (p_mmhg**3 + 150.0 * p_mmhg) + 1.0)


def build_rows():
    rows = []
    for p in PO2_MMHG:
        kpa = round(p * MMHG_PER_KPA, 2)
        so2 = round(saturation(p), 1)
        rows.append([p, kpa, so2, SRC, DOI])
    return rows


ROWS = build_rows()


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/o2-saturation.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(ROWS)} rows in extract/o2-saturation.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
