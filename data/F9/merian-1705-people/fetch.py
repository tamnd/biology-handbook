"""Make the extracts of the data lab "One plate, one licence" of F9, Chapter 4: who stands in the texts of Merian's book of 1705.

Source: the transcription of Maria Sibylla Merian, Metamorphosis insectorum Surinamensium (Amsterdam, 1705), in Dutch, by the
readers of Wikisource, revision 187880 (ref merian1705wikisource). The scans are at the Internet Archive (ref merian1705surinam).

extract/plates.csv: one row for each of the 60 texts. The script counts words in the part of the text that Merian wrote, and
leaves out the note of Caspar Commelin at the foot, which is the last paragraph (list NOTE). It counts
- indigenous: "Indiaan", "Indianen", "Indiaanen" (not the plant name "Indiaansche Jasmynboom" of plate 8),
- enslaved: "Slaven", "Slavinne", "Slavinnen", and "Swarten" as a word for people,
- inhabitants: "Inwoonders", "Inwoonderen", which may mean anybody who lives there.
The column "part" is not counted: we read each text that has a word of the first two groups and wrote what these people do in it.
Plate 21 has no heading in the transcription. We read it on the scan: no word of the three groups stands in it.

extract/five-plates.csv: read by eye on the scans, not by this script: the engraver who signed, and the address of the scan.

Run: uv run --no-project python -I fetch.py FOLDER
     downloads the page into FOLDER, an empty folder outside this repository, unless it is there; then writes the extracts and
     SHA256SUMS here. The file is data from outside: never run a file from it.
"""

import csv
import hashlib
import html
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "merian.html"
URL = "https://nl.wikisource.org/w/index.php?title=Merian_-_Metamorphosis_(1705)/Gehele_tekst&oldid=187880"
GROUPS = {
    "indigenous": r"\bIndiaa?n(?:en)?\b",
    "enslaved": r"\bSlaven\b|\bSlavinnen?\b|\bSwarten\b",
    "inhabitants": r"\b[Ii]nwoonder(?:s|en)\b",
}
# Plates whose last paragraph is a note by Commelin and names people of a group (read by us).
NOTE = {4}
PART = {
    4: "use a thing", 5: "use a thing", 10: "use a thing", 19: "give a name", 27: "bring and tell", 30: "stand in a comparison",
    36: "dig, carry and cut a way", 37: "use a thing", 44: "use a thing", 45: "tell", 48: "give a name", 49: "bring and tell",
    51: "give a name", 54: "give a name", 55: "use a thing", 59: "use a thing",
}
FIVE = [
    (22, "red lilies", "P. Sluyter", "n74"), (27, "apple of Sodom", "P. Sluyter", "n89"),
    (36, "no name", "P. Sluyter", "n116"), (45, "Flos Pavonis", "P. Sluyter", "n143"), (49, "pomegranate", "J. Mulder", "n155"),
]
SCAN = "https://archive.org/details/Metamorphosisin00Meri/page/"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1]) / NAME
    if not path.exists():
        ask = urllib.request.Request(URL, headers={"User-Agent": "research-script/1.0"})
        with urllib.request.urlopen(ask, timeout=120) as answer:
            path.write_bytes(answer.read())
    t = re.sub(r"(?i)<(br|/p|/h\d|/div)[^>]*>", "\n", path.read_text(encoding="utf-8"))
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    parts = re.split(r"DE\s+[XVIL]+\.\s+AFBEELDING\.", t[re.search(r"DE\s+I\.\s+AFBEELDING\.", t).start():])[1:]
    assert len(parts) == 59, len(parts)
    texts = {n if n <= 20 else n + 1: p for n, p in enumerate(parts, 1)}
    texts[21] = ""
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    total = {g: 0 for g in GROUPS}
    either = 0
    with (out / "plates.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["plate", *GROUPS, "part"])
        for n in range(1, 61):
            lines = [line for line in texts[n].split("\n") if len(line) > 60]
            own = " ".join(lines[:-1] if n in NOTE else lines)
            found = [len(re.findall(p, own)) for p in GROUPS.values()]
            for g, k in zip(GROUPS, found):
                total[g] += k > 0
            either += found[0] + found[1] > 0
            assert (found[0] + found[1] > 0) == (n in PART), n
            w.writerow([n, *found, PART.get(n, "")])
    with (out / "five-plates.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["plate", "plant_in_the_text", "engraver_signed", "scan"])
        for n, plant, hand, page in FIVE:
            w.writerow([n, plant, hand, SCAN + page])
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for p, name in [(path, NAME)] + [(out / n, f"extract/{n}") for n in ("plates.csv", "five-plates.csv")]:
            f.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}\n")
    print("60 texts; texts with a word of the group:", total, "| indigenous or enslaved people:", either)
    return 0


if __name__ == "__main__":
    sys.exit(main())
