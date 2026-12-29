"""Make the extract of the data lab "Who was in the room?" of F11, Chapter 14: the authors of two calls in Science, counted.

List 1: "Confronting risks of mirror life", 2024, 38 authors (ref adamala2024).
List 2: "Global citizen deliberation on genome editing", 2020, 25 authors (ref dryzek2020).

extract/countries.csv: authors by the country of the institution that stands beside the name.
    Counted by hand and typed below. List 1: the page of the working group (ref mbdf2026group), which names 38 people, 26 institutions
    and nine countries. List 2: the affiliations on the first two pages of the accepted manuscript in the repository of the
    University of Cambridge, https://doi.org/10.17863/CAM.117552, for 24 authors; the author who joined in the printed list works in Germany.
extract/fields.csv: authors by broad field, counted by this script from OpenAlex. OpenAlex sorts the works of a person into
    topics, and each topic into one of four domains. The domain with the most works counts. A person with fewer than ten works
    in OpenAlex, or with no record there, counts as "too few records".

The extracts hold counts only. No row stands for a person.

Run: uv run --no-project python -I fetch.py FOLDER
     downloads the records of OpenAlex into FOLDER, an empty folder outside this repository, unless they are there; then writes
     the extracts and SHA256SUMS here.
"""

import csv
import hashlib
import json
import sys
import time
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://api.openalex.org/"
WORKS = {"mirror_life_2024": "10.1126/science.ads9158", "citizens_2020": "10.1126/science.abb5931"}
DOMAINS = ["Life Sciences", "Physical Sciences", "Health Sciences", "Social Sciences"]
COUNTRIES = {
    "mirror_life_2024": {"United States": 25, "United Kingdom": 4, "China": 3, "Brazil": 1, "France": 1, "Germany": 1, "India": 1,
                         "Japan": 1, "Singapore": 1},
    "citizens_2020": {"Australia": 10, "France": 3, "United Kingdom": 3, "Brazil": 2, "United States": 2, "Belgium": 1, "Canada": 1,
                      "Denmark": 1, "Germany": 1, "South Africa": 1},
}


def get(folder, name, address):
    path = folder / name
    if not path.exists():
        with urllib.request.urlopen(API + address, timeout=60) as answer:
            path.write_bytes(answer.read())
        time.sleep(0.2)
    return json.loads(path.read_text(encoding="utf-8"))


def field(folder, author):
    if not author.get("id"):
        return "too few records"
    key = author["id"].rsplit("/", 1)[-1]
    record = get(folder, key + ".json", "authors/" + key)
    if record["works_count"] < 10:
        return "too few records"
    count = Counter()
    for topic in record["topics"]:
        count[topic["domain"]["display_name"]] += topic["count"]
    return count.most_common(1)[0][0]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    fields = {}
    for name, doi in WORKS.items():
        people = get(folder, name + ".json", "works/doi:" + doi)["authorships"]
        assert len(people) == sum(COUNTRIES[name].values())
        fields[name] = Counter(field(folder, p["author"]) for p in people)
    with (out / "countries.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", *COUNTRIES])
        rows = sorted(set().union(*COUNTRIES.values()), key=lambda c: (-sum(d.get(c, 0) for d in COUNTRIES.values()), c))
        for c in rows:
            w.writerow([c, *(d.get(c, 0) for d in COUNTRIES.values())])
    with (out / "fields.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["field", *fields])
        for d in [*DOMAINS, "too few records"]:
            w.writerow([d, *(c[d] for c in fields.values())])
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for n in ("countries.csv", "fields.csv"):
            f.write(f"{hashlib.sha256((out / n).read_bytes()).hexdigest()}  extract/{n}\n")
    print({n: sum(c.values()) for n, c in fields.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
