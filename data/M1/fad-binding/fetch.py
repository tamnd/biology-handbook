"""Write the extract of the data lab "Read a dissociation constant from a table" of M1, Chapter 8, and check it.

The numbers are the readings behind Figure S6 of Maes and others [@maes2025]: the binding of the small molecule FAD to the protein
MnmG of a bacterium. The authors gave the workbook to Zenodo under CC BY 4.0 [@maresmejia2025], file Maes_et_al_FigS6_Source_data.xlsx
of https://doi.org/10.5281/zenodo.15789718. It was downloaded on 2026-12-28, and its cells were copied into the rows below. The readings
are rounded to 0.001 and the scaled readings to 0.0001. The workbook stays out of git.

Conditions, from the workbook: 25 degrees Celsius, 20 mM HEPES pH 7.5, 75 mM NaCl, 75 mM KCl, 5 micromolar FAD in each tube. FAD shines
less when it sits in the protein.

Columns:
  tab               the tab of the workbook: A is MnmG by itself, B to D have the partner protein MnmE with it (B with GppNHp,
                    C with GDP, each 100 micromolar, D with no nucleotide)
  protein_uM        total concentration of MnmG in the tube, in micromolar
  reading_1 to 3    fluorescence of three series, in the units of the instrument; empty where the workbook is empty
  scaled_1 to 3     the same scaled by the authors, from 0 at the weakest protein to 1 at the lowest reading of a series (tab A has other ends)

Run: python fetch.py           writes extract/fad-binding.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "fad-binding.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["tab", "protein_uM", "reading_1", "reading_2", "reading_3", "scaled_1", "scaled_2", "scaled_3"]

ROWS = [
    ["A", 350.0, 60.76, None, 65.316, 1.314, None, 0.9904],
    ["A", 200.0, 63.6, 67.104, 64.829, 1.03, 1.0, 1.0575],
    ["A", 150.0, 64.1, 66.574, 64.964, 0.98, 1.1004, 1.0389],
    ["A", 100.0, 65.1, 67.286, 66.435, 0.88, 0.9655, 0.8361],
    ["A", 75.0, 66.7, 67.37, 66.712, 0.72, 0.9495, 0.7978],
    ["A", 50.0, 68.6, 69.084, 68.332, 0.53, 0.6246, 0.5745],
    ["A", 25.0, 70.1, 71.264, 70.667, 0.38, 0.211, 0.2526],
    ["A", 12.5, 72.3, 72.149, 70.974, 0.16, 0.0433, 0.2104],
    ["A", 1.5625, 73.9, 72.377, 72.499, 0.0, 0.0, 0.0],
    ["B", 167.0, 35.89, 39.98, 41.3, 1.0, 0.9932, 1.0],
    ["B", 110.9635, 36.24, 40.17, None, 0.9928, 0.9889, None],
    ["B", 76.7816, 36.57, 39.68, None, 0.986, 1.0, None],
    ["B", 51.1877, 37.62, 39.98, None, 0.9643, 0.9932, None],
    ["B", 33.0966, 39.56, 42.24, None, 0.9243, 0.9422, None],
    ["B", 22.6109, 43.39, 44.56, 43.8, 0.8452, 0.8898, 0.9337],
    ["B", 15.8131, 49.63, 49.75, 46.9, 0.7165, 0.7726, 0.8515],
    ["B", 11.0395, 56.15, 55.3, 52.61, 0.5819, 0.6472, 0.7],
    ["B", 5.5197, 67.61, 67.14, 61.63, 0.3454, 0.3799, 0.4607],
    ["B", 2.7599, 75.6, 75.42, 70.6, 0.1806, 0.1929, 0.2228],
    ["B", 1.3799, 80.59, 79.81, 75.34, 0.0776, 0.0937, 0.0971],
    ["B", 0.69, 83.35, 82.56, 77.78, 0.0206, 0.0316, 0.0324],
    ["B", 0.345, 84.18, 83.72, 78.75, 0.0035, 0.0054, 0.0066],
    ["B", 0.1725, 84.35, 83.96, 79.0, 0.0, 0.0, 0.0],
    ["C", 167.0, 43.115, 35.972, 42.107, 0.946, 1.0, 0.9484],
    ["C", 110.9635, 41.323, 37.713, 41.667, 0.9993, 0.957, 0.9612],
    ["C", 76.7816, 41.298, 37.791, 40.334, 1.0, 0.955, 1.0],
    ["C", 51.1877, 42.384, 39.566, 41.064, 0.9678, 0.9112, 0.9787],
    ["C", 33.0966, 46.649, 43.615, 44.12, 0.841, 0.8111, 0.8897],
    ["C", 22.6109, 50.77, 47.862, 49.0, 0.7186, 0.7061, 0.7475],
    ["C", 15.8131, 55.433, 53.891, 53.334, 0.5801, 0.5571, 0.6213],
    ["C", 11.0395, 60.71, 58.363, 58.389, 0.4234, 0.4465, 0.474],
    ["C", 5.5197, 67.982, 67.228, 66.386, 0.2074, 0.2274, 0.241],
    ["C", 2.7599, 71.656, 72.099, 71.007, 0.0982, 0.107, 0.1063],
    ["C", 1.3799, 73.46, 74.353, 73.588, 0.0446, 0.0512, 0.0311],
    ["C", 0.69, 74.171, 75.628, 74.244, 0.0235, 0.0197, 0.012],
    ["C", 0.345, 74.696, 76.324, 74.339, 0.0079, 0.0025, 0.0093],
    ["C", 0.1725, 74.962, 76.426, 74.657, 0.0, 0.0, 0.0],
    ["D", 167.0, 44.15, 50.66, 50.655, 0.953, 0.8668, 0.8631],
    ["D", 110.9635, 42.87, 48.89, 48.272, 0.9934, 0.9236, 0.9424],
    ["D", 76.7816, 42.66, 47.18, 46.603, 1.0, 0.9785, 0.998],
    ["D", 51.1877, 45.19, 46.51, 46.542, 0.9202, 1.0, 1.0],
    ["D", 33.0966, 48.97, 50.54, 48.528, 0.8009, 0.8706, 0.9339],
    ["D", 22.6109, 52.43, 55.2, 52.842, 0.6917, 0.721, 0.7903],
    ["D", 15.8131, 56.86, 58.18, 57.431, 0.5519, 0.6254, 0.6375],
    ["D", 11.0395, 61.61, 62.08, 61.957, 0.402, 0.5002, 0.4869],
    ["D", 5.5197, 66.12, 69.52, 69.273, 0.2597, 0.2613, 0.2433],
    ["D", 2.7599, 70.09, 73.83, 73.272, 0.1344, 0.123, 0.1102],
    ["D", 1.3799, 72.78, 76.04, 75.414, 0.0495, 0.052, 0.0389],
    ["D", 0.69, 73.93, 76.7, 76.302, 0.0133, 0.0308, 0.0093],
    ["D", 0.345, 74.07, 77.15, 76.478, 0.0088, 0.0164, 0.0035],
    ["D", 0.1725, 74.35, 77.66, 76.583, 0.0, 0.0, 0.0],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/fad-binding.csv\n"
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
    print(f"{len(ROWS)} rows in extract/fad-binding.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
