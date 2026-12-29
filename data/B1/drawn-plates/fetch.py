"""Make the data of the lab "Count the colonies" of B1, Chapter 7: five plates that a program drew. Nothing here was measured.

The truth is made up: a cup of water with TRUTH cells in each millilitre that can form a colony, each cell by itself and none in a clump.
Each plate gets 0.1 mL of a dilution. The number of cells that lands on a plate is drawn from the Poisson distribution with
the mean TRUTH * dilution * 0.1. Each cell gets a place, equally likely everywhere in a circle with a radius of 41 mm, and its
colony gets a radius between 0.7 and 1.4 mm. The seed is fixed, so the run always gives the same five plates. It was set to 7,
the number of the chapter, before the first run.

extract/plates.csv: one row for each plate: its name, the dilution and the volume on it.
extract/colonies.csv: one row for each cell that landed: plate, x and y of its colony in millimetres from the middle, radius.
On the crowded plate some colonies touch or cover each other, so an eye counts fewer than there are rows.

Run: python fetch.py           writes the two files and SHA256SUMS
     python fetch.py --check   makes the files again and compares, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import io
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = 7
TRUTH = 400_000
VOLUME = 0.1
PLATES = [("A", 2), ("B1", 3), ("B2", 3), ("B3", 3), ("C", 4)]


def poisson(rng, mean):
    """Count the arrivals of a random stream in one unit of time, with `mean` arrivals on average."""
    n, t = 0, rng.expovariate(mean)
    while t < 1:
        n += 1
        t += rng.expovariate(mean)
    return n


def make():
    rng = random.Random(SEED)
    plates, colonies = io.StringIO(), io.StringIO()
    plates.write("plate,dilution,volume_ml\n")
    colonies.write("plate,x_mm,y_mm,radius_mm\n")
    for name, k in PLATES:
        plates.write(f"{name},{10**-k:.{k}f},{VOLUME}\n")
        for _ in range(poisson(rng, TRUTH * 10**-k * VOLUME)):
            r = 41 * math.sqrt(rng.random())
            a = 2 * math.pi * rng.random()
            colonies.write(f"{name},{r * math.cos(a):.1f},{r * math.sin(a):.1f},{rng.uniform(0.7, 1.4):.2f}\n")
    return {"extract/plates.csv": plates.getvalue(), "extract/colonies.csv": colonies.getvalue()}


if __name__ == "__main__":
    files = make()
    if "--check" in sys.argv:
        bad = [f for f, text in files.items() if (HERE / f).read_text() != text]
        sys.exit(f"different: {bad}" if bad else print("the same five plates"))
    (HERE / "extract").mkdir(exist_ok=True)
    for f, text in files.items():
        (HERE / f).write_text(text)
    (HERE / "SHA256SUMS").write_text("".join(f"{hashlib.sha256(t.encode()).hexdigest()}  {f}\n" for f, t in files.items()))
