"""Write the extract of the data lab "Who escapes?" of C1, Chapter 2: the sizes of 16 cells, and check it.

The rows were typed from the papers in the column `source` (keys of refs/). A size in a paper is a fact, and no paper has
all of them in one file, so there is nothing to download. Each paper was opened on 2026-12-22.

A row has the longest length of the cell in micrometres (`length_um`), and its low and high value where the source gives
a range. `volume_um3` and `surface_um2` are there only when the source measured them. `shape` is the shape that the lab
uses: `ball` for a cell that is close to a ball. `grade` is `measured`, `largest` (the largest cell that was found or
that the source names) or `estimated` (calculated from a measured volume or area; the note says how).

Run: python fetch.py           writes extract/cell-sizes.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "cell-sizes.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["cell", "organism", "shape", "length_um", "low_um", "high_um", "width_um", "volume_um3", "surface_um2",
        "condition", "grade", "source", "doi", "note"]


def ball(volume):
    """The width of a ball with this volume."""
    return round(2 * (3 * volume / (4 * math.pi)) ** (1 / 3), 1)


def like_human(volume):
    """The width of a red cell with this volume and the shape of the human one: 7.5 um wide with 99 um3."""
    return round(7.5 * (volume / 99) ** (1 / 3), 1)


LIKE = "The length is calculated from the volume, for a cell with the shape of a human red cell 7.5 um wide."

ROWS = [
    ["bacterium", "escherichia-coli", "rod", 3.9, 3.0, 4.8, 1.3, 4.4, "",
     "strain BW25113, growing fast in LB medium", "measured", "volkmer2011", "10.1371/journal.pone.0023126", ""],
    ["baker's yeast", "saccharomyces-cerevisiae", "ball", ball(65), "", "", ball(65), 65, "",
     "strain cdc28-13, before it is stopped", "estimated", "neurohr2019", "10.1016/j.cell.2019.01.018",
     "The length is the width of a ball with the measured volume."],
    ["mouse red blood cell", "mus-musculus", "disc", like_human(50.7), "", "", "", 50.7, "",
     "20 males of the strain C57BL/6", "estimated", "silvasantana2020", "10.1002/ame2.12139", LIKE],
    ["human red blood cell", "homo-sapiens", "disc", 7.5, 7, 8, "", 99, 149,
     "volume and surface: 2562 single cells of healthy donors", "measured", "namvar2021; milo2015",
     "10.1111/cmi.13270", "The width is from milo2015."],
    ["elephant red blood cell", "loxodonta-africana", "disc", like_human(121), "", "", "", 121, "",
     "23 free elephants in Kruger National Park", "estimated", "steyrer2021", "10.3389/fvets.2021.599387", LIKE],
    ["cancer cell of the bowel", "homo-sapiens", "ball", 13.9, "", "", 13.9, 1418, "",
     "cell line DLD1 in culture", "measured", "grimes2014", "10.1098/rsif.2013.1124", ""],
    ["HeLa cell", "homo-sapiens", "flat", 20, "", "", "", 2000, "",
     "cell line in culture, spread on glass", "measured", "milo2015", "10.1201/9780429258770",
     "Rounded numbers from a review."],
    ["cheek cell", "homo-sapiens", "flat", 71, 62, 81, "", "", "",
     "25 healthy adults who do not smoke", "measured", "choudhary2024", "10.4103/jpbs.jpbs_1061_24", ""],
    ["human egg", "homo-sapiens", "ball", 120, "", "", 120, "", "",
     "full-grown egg cell", "measured", "milo2015", "10.1201/9780429258770", "Rounded number from a review."],
    ["onion skin cell", "allium-cepa", "box", 300, "", "", "", "", "",
     "outer scales of bulbs from markets", "estimated", "khoulali2025", "10.3390/ijms26072946",
     "The source gives an area of 17500 to 26800 um2; the length is for a box 4 times as long as wide. Mostly vacuole."],
    ["giant sulfur bacterium of Namibia", "thiomargarita-namibiensis", "ball", 750, "", "", 750, "", "",
     "sediment off the coast of Namibia", "largest", "schulz2001", "10.1146/annurev.micro.55.1.105",
     "Mostly vacuole, with a thin layer of cytoplasm."],
    ["frog egg", "xenopus-laevis", "ball", 1250, 1200, 1300, 1250, "", "",
     "full-grown oocyte", "measured", "milo2015", "10.1201/9780429258770", "Filled with yolk, a store for the embryo."],
    ["giant sulfur bacterium of Guadeloupe", "thiomargarita-magnifica", "thread", 9720, 5470, 13970, "", "", "",
     "on sunken mangrove leaves", "measured", "volland2022", "10.1126/science.abb3634",
     "Vacuole: 73 percent of the volume. Layer of cytoplasm: 3.3 um. Some cells reach 20000 um."],
    ["stonewort cell", "chara-corallina", "thread", 100000, "", "", 1000, "", "",
     "cell between two nodes of the stem", "largest", "goldstein2015", "10.1098/rsfs.2015.0030",
     "Streams at up to 100 um/s."],
    ["seaweed", "caulerpa-taxifolia", "thread", 1000000, "", "", "", "", "",
     "creeping stem of the whole alga", "largest", "ranjan2015", "10.1371/journal.pgen.1004900",
     "One cell with many nuclei; the stem can be longer than this."],
    ["motor nerve cell", "homo-sapiens", "thread", 1000000, "", "", "", "", "",
     "the longest axons of an adult", "largest", "maday2014", "10.1016/j.neuron.2014.10.019",
     "Motors carry cargo along the axon."],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/cell-sizes.csv\n"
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
    print(f"{len(ROWS)} rows in extract/cell-sizes.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
