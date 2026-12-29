"""Write the extracts of the data set "The melting of DNA, measured in 1962" of G2, Chapter 2, and check them.

All rows come from one paper [@marmur1962], read on 2026-12-29.

extract/curves.csv    three of the nine curves of Figure 1: DNA of Escherichia coli K12, warmed in solutions of KCl
  kcl_mol_per_l       amount of potassium chloride in the solution
  temperature_c       temperature of the point, in degrees Celsius
  absorbance          light of 260 nm that the sample absorbs, divided by what it absorbs before it is warmed
  The paper prints no table of these points. This repository measured the place of each printed dot on the picture of the
  page, so a temperature is good to about 0.2 degrees and an absorbance to about 0.005. The readings of the thermometer in this
  figure are not corrected; the paper says that the true temperature is about 1 degree higher near 90 degrees.
extract/tm.csv        rows of Tables 1 to 3: every kind of living thing or virus with both a measured melting
                      temperature and a measured share of G and C
  source              the name that the paper gives
  tm_c                melting temperature in degrees Celsius, corrected, in 0.15 mol/L NaCl with 0.015 mol/L sodium citrate
  gc_percent          share of G and C, in percent of all bases, from chemical analyses that the paper collected

Run: python fetch.py           writes the two files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

CURVES = {
    "0.01": "67.0 1.067,69.1 1.163,71.1 1.254,74.1 1.374,76.4 1.398,81.0 1.401",
    "0.10": "81.0 1.017,83.3 1.054,85.0 1.085,86.8 1.182,89.2 1.369,90.5 1.389,91.6 1.394,94.1 1.394",
    "1.0": "88.5 1.008,90.7 1.011,93.6 1.026,95.5 1.045,97.6 1.116,99.4 1.306,101.2 1.393,103.3 1.421,104.1 1.429",
}

TM = """Proteus vulgaris,85,36.5
Shigella dysenteriae,90.5,53.4
Salmonella typhosa,90.5,53.3
Escherichia coli,90.5,50.1
Salmonella typhimurium,91,50.2
Serratia marcescens,93.5,58
Aerobacter aerogenes,93.5,57.1
Diplococcus pneumoniae,85.5,38.5
Clostridium perfringens,80.5,31
Bacillus cereus,83,35
Bacillus thuringiensis,83.5,35.9
Bacillus megaterium,85,37.6
Bacillus subtilis,87.5,42.4
Bacillus licheniformis,88.5,50.7
Pasteurella tularensis,83,34.7
Brucella abortus,92.5,57.9
Vibrio cholerae,89,43.3
Pseudomonas fluorescens,94.5,63.0
Pseudomonas aeruginosa,97,67
Azotobacter vinelandii,94.5,56.3
Mycobacterium phlei,97,66.4
Micrococcus pyogenes var. aureus,83.5,34
Sarcina lutea,98,72
Micrococcus lysodeikticus,99.5,71.9
Neisseria catarrhalis,86.5,40.7
Neisseria perflava,90,50.4
Neisseria sicca,90,51.5
Neisseria flavescens,90,49.2
Neisseria meningitidis,91,51.3
phage T2r+,83,35
phage T4r+,84,34.4
phage T6r+,83,34.2
phage lambda,89,50.0
phage T7,89.5,48.0
phage T3,90,49.6
wheat,88.5,46.6
human,86.5,41.4
mouse,86.5,41.9
rat,86.5,41.4
calf,87,41.9
chicken,87.5,41.7
salmon,87.5,41.2
yeast,85,35.7"""


def tables():
    curves = [["kcl_mol_per_l", "temperature_c", "absorbance"]]
    for salt, points in CURVES.items():
        curves += [[salt, *p.split()] for p in points.split(",")]
    tm = [["source", "tm_c", "gc_percent"], *(line.split(",") for line in TM.splitlines())]
    return {"extract/curves.csv": curves, "extract/tm.csv": tm}


def text(rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    files = {name: text(rows) for name, rows in tables().items()}
    sums = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in files.items())
    if "--check" in sys.argv[1:]:
        same = True
        for name, data in files.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extracts are as the script writes them." if same else "The extracts differ from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(data)
        print(f"{data.count(10) - 1} rows in {name}")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
