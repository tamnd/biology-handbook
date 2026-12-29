"""Write the extract of the data lab "Run the squid" of F5, Chapter 11, and check it.

The extract has four files.

  BIOMD0000000020_url.xml  the squid nerve of Hodgkin and Huxley (1952) as BioModels keeps it, in SBML. It is the raw
                           file, byte for byte, under CC0. The script downloads it when it is missing.
  constants.csv            the constants of the model, read by this script from the SBML file, in its old sign and in
                           the sign of the chapter (inside less negative = positive, counted from rest).
  gates.csv                Tables 1 and 2 of the paper: the gates n, m and h of axon 17 at each held voltage.
  spikes.csv               Table 4 of the paper: the spikes that its authors computed for a short shock.

The rows of gates.csv and spikes.csv were typed from the printed tables on 2026-12-29 and read a second time against the
image of the page. A value that the paper prints in brackets, because it could not be measured well, has `yes` in the
column `in_brackets`. An empty cell is a value that the paper does not give.

Run: python fetch.py           writes the extract, then SHA256SUMS
     python fetch.py --check   checks the extract against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library. It needs a network only when the SBML file is missing.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
SUMS = os.path.join(HERE, "SHA256SUMS")
SBML = "BIOMD0000000020_url.xml"
URL = "https://www.ebi.ac.uk/biomodels/model/download/BIOMD0000000020?filename=" + SBML
SBML_SHA = "5fbf09694a5fc3ec4ccec2bb8ba89909faeabb9ea709f44a555c994954f444cf"

GATES_HEAD = ["gate", "held_mV", "conductance_mS_per_cm2", "at_rest_value", "tau_ms", "alpha_per_ms", "beta_per_ms",
              "in_brackets"]

# Table 1, potassium: held voltage, g_K, n at rest, tau_n, alpha_n, beta_n
N = [
    (109, 20.70, .961, 1.05, .915, .037), (100, 20.00, .953, 1.10, .866, .043), (88, 18.60, .935, 1.25, .748, .052),
    (76, 17.00, .915, 1.50, .610, .057), (63, 15.30, .891, 1.70, .524, .064), (51, 13.27, .859, 2.05, .419, .069),
    (38, 10.29, .806, 2.60, .310, .075), (32, 8.62, .772, 3.20, .241, .071), (26, 6.84, .728, 3.80, .192, .072),
    (19, 5.00, .674, 4.50, .150, .072), (10, 1.47, .496, 5.25, .095, .096), (6, 0.98, .448, 5.25, .085, .105),
]
# Table 2, sodium: held voltage, g'_Na, m at rest, tau_m, alpha_m, beta_m
M = [
    (109, 40.3, .980, .140, 7.0, .14), (100, 42.6, .997, .160, 6.2, .02), (88, 46.8, 1.029, .200, 5.15, -.14),
    (76, 39.5, .975, .189, 5.15, .13), (63, 38.2, .963, .252, 3.82, .15), (51, 30.7, .895, .318, 2.82, .33),
    (38, 20.0, .778, .382, 2.03, .58), (32, 15.3, .709, .520, 1.36, .56), (26, 7.90, .569, .600, .95, .72),
    (19, 1.44, .323, .400, .81, 1.69), (10, .13, .145, .220, .66, 3.9), (6, .046, .103, .200, .51, 4.5),
]
# Table 2, sodium: held voltage, h at rest, tau_h, alpha_h, beta_h
H = [
    (109, 0, .67, 0, 1.50), (100, 0, .67, 0, 1.50), (88, 0, .67, 0, 1.50), (76, 0, .84, 0, 1.19), (63, 0, .84, 0, 1.19),
    (51, 0, 1.06, 0, .94), (38, 0, 1.27, 0, .79), (32, 0, 1.33, 0, .75), (26, .029, 1.50, .02, .65),
    (19, .069, 2.30, .03, .40), (10, .263, 5.52, .05, .13), (6, .388, 6.73, .06, .09),
]
SPIKES_HEAD = ["kind", "temperature_C", "shock_mV", "peak_mV", "undershoot_mV", "peak_conductance_mS_per_cm2",
               "greatest_rise_V_per_s"]
SPIKES = [
    ("whole membrane together", 6.3, 100, 108.8, "", "", ""),
    ("whole membrane together", 6.3, 90, 108.5, "", 44.8, ""),
    ("whole membrane together", 6.3, 15, 105.4, 11.2, 37.0, 311),
    ("whole membrane together", 6.3, 7, 102.1, "", 33.4, 277),
    ("whole membrane together", 18.5, 15, 96.8, 10.5, 30.7, 564),
    ("travelling along the axon", 18.5, "", 90.5, 9.7, 32.6, 431),
]


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def gates():
    rows = [("n", v, g, x, t, a, b, "no") for v, g, x, t, a, b in N]
    rows += [("m", v, g, x, t, a, b, "yes" if v in (109, 100, 88) else "no") for v, g, x, t, a, b in M]
    rows += [("h", v, "", x, t, a, b, "yes") for v, x, t, a, b in H]
    return table(GATES_HEAD, rows)


def constants(sbml):
    """The constants of the model from the SBML text. The file has the old sign, so each voltage is turned round."""
    root = ET.fromstring(sbml)
    val = {}
    for el in root.iter():
        if el.tag.endswith("}parameter") and el.get("value"):
            val[el.get("id")] = float(el.get("value"))
    want = [("Cm", "capacitance", "uF/cm^2", 1), ("g_Na", "greatest sodium conductance", "mS/cm^2", 1),
            ("g_K", "greatest potassium conductance", "mS/cm^2", 1), ("g_L", "leak conductance", "mS/cm^2", 1),
            ("V_Na", "sodium voltage", "mV", -1), ("V_K", "potassium voltage", "mV", -1),
            ("V_L", "leak voltage", "mV", -1), ("m", "gate m at rest", "1", 1), ("h", "gate h at rest", "1", 1),
            ("n", "gate n at rest", "1", 1)]
    lower = {k.lower(): v for k, v in val.items()}
    rows = [(k, what, unit, f"{lower[k.lower()]:g}", f"{s * lower[k.lower()]:g}") for k, what, unit, s in want]
    return table(["name_in_file", "meaning", "unit", "value_in_file", "value_in_chapter"], rows)


def main():
    check = "--check" in sys.argv[1:]
    path = os.path.join(OUT, SBML)
    if not os.path.exists(path):
        if check:
            print("The SBML file is missing.")
            return 1
        os.makedirs(OUT, exist_ok=True)
        with urllib.request.urlopen(URL, timeout=60) as r:
            raw = r.read()
        with open(path, "wb") as f:
            f.write(raw)
    with open(path, "rb") as f:
        sbml = f.read()
    if hashlib.sha256(sbml).hexdigest() != SBML_SHA:
        print("The SBML file differs from the one that was read on 2026-12-29.")
        return 1
    files = {"constants.csv": constants(sbml), "gates.csv": gates(), "spikes.csv": table(SPIKES_HEAD, SPIKES)}
    sums = "".join(f"{hashlib.sha256(d).hexdigest()}  extract/{n}\n" for n, d in sorted({SBML: sbml, **files}.items()))
    if check:
        same = True
        for name, data in files.items():
            with open(os.path.join(OUT, name), "rb") as f:
                same = same and f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    for name, data in files.items():
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    print(f"{len(files) + 1} files in extract/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
