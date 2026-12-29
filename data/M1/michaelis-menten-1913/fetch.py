"""Write the extracts of the data lab "Fit the rate table of 1913" of M1, Chapter 11, and check them.

The rows are numbers that Michaelis and Menten printed in 1913 [@michaelis1913], read from the English translation that
Johnson and Goody published as the supporting information of their paper of 2011 [@johnson2011]. The enzyme is invertase.
It splits sucrose into glucose and fructose, and the split turns the plane of polarised light: the change of the rotation
of the solution, in degrees, tells how much sucrose is gone. All runs were at 25 degrees Celsius in an acetate buffer of
about pH 4.7.

extract/rates.csv     the initial rates, one row for one starting concentration
  experiment          the number of the series in the paper: 1, 2 or 4 (each has its own amount of enzyme)
  sucrose_mol_per_l   starting concentration of sucrose, in mol/L
  rate_printed        the initial rate as the table prints it
  rate_deg_per_min    the same rate in degrees per minute
  page                page of the translation with the table
extract/progress.csv  the progress of experiment 1: the change of the rotation in time
  run                 the number of the run in Table I of the paper
  sucrose_mol_per_l   starting concentration of sucrose, in mol/L
  time_min            time after the start, in minutes
  change_deg          change of the rotation since the start, in degrees

Three points about the old print:
  The rates of experiment 1 are printed as 3.636 and so on. The rows of Table I and the axis of Figure 1a show that this
  is a hundredth of a degree per minute, so rate_deg_per_min is the printed number divided by 100.
  The rates of experiment 3 are left out. The translators found that the printed table does not agree with its own
  figure, and they read other values from the figure with a micrometer.
  The time "24 Std." (24 hours) is written as 1440 minutes. In run 3b the paper prints the times 21 and 22 minutes with a
  large step between them; the second may be a misprint. It is kept as printed.

Run: python fetch.py           writes the two files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The rows were typed from the translation, which is the
file bi201284u_si_001.pdf at https://doi.org/10.1021/bi201284u.s001 (opened 2026-12-28).
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# experiment: (page of the translation, what one printed unit is in degrees per minute, [(sucrose, printed rate), ...])
RATES = {
    1: (5, 0.01, [("0.3330", "3.636"), ("0.1670", "3.636"), ("0.0833", "3.236"), ("0.0416", "2.666"), ("0.0208", "2.114"),
                  ("0.0104", "1.466"), ("0.0052", "0.866")]),
    2: (7, 1, [("0.7700", "0.0630"), ("0.3850", "0.0750"), ("0.1920", "0.0750"), ("0.0960", "0.0682"), ("0.0480", "0.0583"),
               ("0.0308", "0.0500"), ("0.0154", "0.0350"), ("0.0077", "0.0267")]),
    4: (10, 1, [("0.770", "0.0297"), ("0.385", "0.0365"), ("0.193", "0.0374"), ("0.096", "0.0345"), ("0.048", "0.0284"),
                ("0.024", "0.0207")]),
}

# run: (sucrose, [(time, change of rotation), ...]), Table I, page 4 of the translation
PROGRESS = {
    "1": ("0.333", [("0", "0"), ("1", "0.043"), ("7", "0.305"), ("14", "0.587"), ("26", "0.980"), ("49", "1.713"),
                    ("75", "2.602"), ("117", "3.968"), ("1052", "18.253")]),
    "2": ("0.167", [("0", "0"), ("1", "0.047"), ("8", "0.374"), ("16", "0.595"), ("28", "1.014"), ("52", "1.851"),
                    ("82", "2.807"), ("103", "3.531"), ("1440", "9.342")]),
    "3a": ("0.0833", [("0", "0"), ("2.5", "0.045"), ("12.5", "0.223"), ("49.5", "1.605"), ("90", "2.620"),
                      ("125", "3.145"), ("151", "3.496"), ("208", "4.102"), ("267", "4.300"), ("1440", "4.483")]),
    "3b": ("0.0833", [("0", "0"), ("1", "0.027"), ("6", "0.163"), ("13", "0.453"), ("21", "0.722"), ("22", "1.092"),
                      ("57", "1.768"), ("90", "2.570"), ("1440", "4.503")]),
    "4": ("0.0416", [("0", "0"), ("2.25", "0.061"), ("10.25", "0.258"), ("30.75", "0.816"), ("61.75", "1.386"),
                     ("90.75", "1.684"), ("112.75", "1.914"), ("132.75", "2.084"), ("154.75", "2.119"), ("1497", "2.189")]),
    "5": ("0.0208", [("0", "0"), ("1", "0.025"), ("6", "0.177"), ("17", "0.394"), ("27", "0.537"), ("38", "0.727"),
                     ("62", "0.877"), ("95", "1.023"), ("1372", "1.136"), ("1440", "1.178")]),
    "6": ("0.0104", [("0", "0"), ("0.5", "0.012"), ("5.5", "0.084"), ("11", "0.151"), ("19", "0.251"), ("35", "0.353"),
                     ("75", "0.459"), ("117", "0.539"), ("149", "0.594"), ("1440", "0.607")]),
    "7": ("0.0052", [("0", "0"), ("1", "0.007"), ("8", "0.054"), ("16", "0.134"), ("28", "0.170"), ("50", "0.238"),
                     ("80", "0.315"), ("114", "0.343"), ("2960", "0.330")]),
}


def tables():
    rates = [["experiment", "sucrose_mol_per_l", "rate_printed", "rate_deg_per_min", "page"]]
    for number, (page, unit, rows) in RATES.items():
        rates += [[number, s, v, f"{float(v) * unit:.5f}", page] for s, v in rows]
    progress = [["run", "sucrose_mol_per_l", "time_min", "change_deg"]]
    for run, (s, rows) in PROGRESS.items():
        progress += [[run, s, t, x] for t, x in rows]
    return {"extract/progress.csv": progress, "extract/rates.csv": rates}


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
