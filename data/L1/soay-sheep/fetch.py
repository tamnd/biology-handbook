"""Write the extract for the figures and the data lab of L1, Chapter 7: the Soay sheep of Hirta, 2002 to 2023, and the
winter index of the North Atlantic Oscillation.

The counts were typed from the annual reports of the St Kilda Soay Sheep Project (refs/soayreports2023.yaml). A row holds:

- `year`: the year of the count, which is made in August.
- `sheep`: the sheep counted on the whole island of Hirta.
- `report`: the year of the annual report in which the number was read.

The winter index comes from the monthly table of the Climate Prediction Center of NOAA, a public domain table. It is the
mean of December, January, February and March. The row for the winter 2002/2003 has the label 2003, the year in which the
winter ends.

Run: python3 -I fetch.py           writes the two files of extract/ from the rows below, then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and writes nothing
     python3 -I fetch.py --nao     downloads the table of NOAA and compares its means with the rows below
The script needs only the Python standard library. The sources were read on 2026-12-29.
"""

import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
NAO = "https://www.cpc.ncep.noaa.gov/products/precip/CWlink/pna/norm.nao.monthly.b5001.current.ascii.table"

COUNTS = [(2002, 902, 2003), (2003, 1568, 2003), (2004, 1996, 2004), (2005, 1362, 2005), (2006, 1794, 2006),
          (2007, 1538, 2007), (2008, 1909, 2008), (2009, 2208, 2009), (2010, 2058, 2010), (2011, 2147, 2011),
          (2012, 1292, 2012), (2013, 1742, 2013), (2014, 1774, 2014), (2015, 1914, 2015), (2016, 1701, 2016),
          (2017, 1813, 2017), (2018, 1401, 2018), (2019, 1810, 2019), (2020, 1379, 2021), (2021, 2132, 2021),
          (2022, 1700, 2022), (2023, 1854, 2023)]
WINTERS = [(2003, 0.04), (2004, 0.31), (2005, 0.21), (2006, -0.24), (2007, 0.63), (2008, 0.51),
           (2009, 0.09), (2010, -1.47), (2011, -0.35), (2012, 1.35), (2013, -0.38), (2014, 0.85),
           (2015, 1.61), (2016, 1.17), (2017, 0.68), (2018, 0.74), (2019, 0.68), (2020, 1.2),
           (2021, -0.13), (2022, 0.96), (2023, 0.23)]


def files():
    yield "extract/counts.csv", "year,sheep,report\n" + "".join(f"{y},{n},{r}\n" for y, n, r in COUNTS)
    yield "extract/winters.csv", "winter_end,nao_dec_to_mar\n" + "".join(f"{y},{v:.2f}\n" for y, v in WINTERS)


def compare():
    with urllib.request.urlopen(NAO, timeout=60) as answer:
        rows = {int(q[0]): [float(v) for v in q[1:]] for q in map(str.split, answer.read().decode().splitlines()[1:])}
    bad = 0
    for y, v in WINTERS:
        mean = (rows[y - 1][11] + sum(rows[y][:3])) / 4
        if abs(mean - v) > 0.0051:
            print(f"{y}: the table gives {mean:.2f}, the extract has {v:.2f}")
            bad += 1
    print("The winters agree with the table of NOAA." if not bad else f"{bad} winters differ.")
    return bad


def main():
    if "--nao" in sys.argv:
        return 1 if compare() else 0
    lines = []
    for name, text in files():
        path = os.path.join(HERE, name)
        if "--check" not in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, "rb") as f:
            lines.append(f"{hashlib.sha256(f.read()).hexdigest()}  {name}\n")
    if "--check" in sys.argv:
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == "".join(lines)
        print("The extract is as it was written." if same else "The extract has changed.")
        return 0 if same else 1
    with open(SUMS, "w", encoding="utf-8") as f:
        f.writelines(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
