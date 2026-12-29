"""Ask GBIF how many records of the lotus it holds for Viet Nam, by year, month, province and data set, and write the extract.

The plant is Nelumbo nucifera, the sacred lotus (taxonKey 2882449). The country filter is country=VN. Each request goes to
the open occurrence search with limit=0, so the answer holds counts and no record. For comparison the script asks for the
counts of all plants (taxonKey 6) in each province. It asks for one answer at a time, waits between two requests, and stops
when the server refuses one. It keeps each answer in a folder that you name, and it does not ask twice for an answer that is
there. The folder must be outside the repository. The answers about the people who sent records hold names. The script writes
only how many people there are and the largest number for one of them, and no name.

For the archive of DNA sequences the script reads the records themselves (205), because only their remarks tell which records
come from the same sample. It writes counts for each date.

The answers are data from outside. The script reads them only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the query: 2026-12-29.
"""

import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.gbif.org/v1/"
LOTUS, PLANTS = 2882449, 6  # keys of the taxonomy of GBIF
WATCHERS = "50c9509d-22c7-4a22-a47d-8c48425ef4a7"  # iNaturalist Research-grade Observations
SEQUENCES = "d8cd16ba-bb74-4420-821e-083f2bac17c2"  # INSDC Sequences
PAUSE = 2  # seconds between two requests
PAGE = 1000  # values of a facet in one answer
LICENCES = {
    "http://creativecommons.org/publicdomain/zero/1.0/legalcode": "CC0 1.0",
    "http://creativecommons.org/licenses/by/4.0/legalcode": "CC BY 4.0",
    "http://creativecommons.org/licenses/by-nc/4.0/legalcode": "CC BY-NC 4.0",
}
FILES = ["years.csv", "months.csv", "provinces.csv", "kinds-of-record.csv", "datasets.csv", "people.csv", "sequences.csv"]


class Archive:
    """The answers of the server, one file for each address."""

    def __init__(self, folder):
        self.folder = folder
        os.makedirs(folder, exist_ok=True)

    def get(self, path, query=()):
        address = API + path + ("?" + urllib.parse.urlencode(query) if query else "")
        name = os.path.join(self.folder, hashlib.sha256(address.encode()).hexdigest()[:20] + ".json")
        if not os.path.exists(name):
            time.sleep(PAUSE)
            request = urllib.request.Request(address, headers={"User-Agent": "data-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=60) as answer:  # an error of the server stops the script
                body = answer.read()
            with open(name, "wb") as f:
                f.write(body)
            with open(os.path.join(self.folder, "addresses.txt"), "a", encoding="utf8") as f:
                f.write(f"{os.path.basename(name)}  {address}\n")
        with open(name, encoding="utf8") as f:
            return json.load(f)

    def facet(self, taxon, field, *more):
        """The number of records of a taxon in Viet Nam, and the number for each value of the field."""
        answer = self.get("occurrence/search", [
            ("country", "VN"), ("taxonKey", taxon), *more, ("limit", 0), ("facet", field), ("facetLimit", PAGE)])
        page = answer["facets"][0]["counts"] if answer["facets"] else []
        if len(page) == PAGE:
            raise ValueError(f"{field} has more than {PAGE} values")
        return answer["count"], {item["name"]: item["count"] for item in page}


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(head)
        writer.writerows(rows)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def digest(name):
    with open(os.path.join(HERE, "extract", name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def by_time(archive, field, values):
    """Rows of a time table: value, all records, records of the watchers, of the sequence archive, of the others."""
    total, counts = archive.facet(LOTUS, field)
    seen, watched = archive.facet(LOTUS, field, ("datasetKey", WATCHERS))
    read_out, sequenced = archive.facet(LOTUS, field, ("datasetKey", SEQUENCES))
    rows = []
    for value in values(counts):
        a, b, c = (x.get(str(value), 0) for x in (counts, watched, sequenced))
        rows.append([value, a, b, c, a - b - c])
    a, b, c = total - sum(counts.values()), seen - sum(watched.values()), read_out - sum(sequenced.values())
    rows.append(["none given", a, b, c, a - b - c])
    return rows


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    archive = Archive(folder)
    head = ["records", "inaturalist", "insdc_sequences", "others"]
    write("years.csv", ["year"] + head, by_time(
        archive, "year", lambda c: range(min(map(int, c)), max(map(int, c)) + 1)))
    write("months.csv", ["month"] + head, by_time(archive, "month", lambda c: range(1, 13)))

    regions = archive.get("geocode/gadm/VNM/subdivisions", [("limit", 100)])
    _, lotus = archive.facet(LOTUS, "gadmLevel1Gid")
    _, plants = archive.facet(PLANTS, "gadmLevel1Gid")
    _, seen = archive.facet(PLANTS, "gadmLevel1Gid", ("datasetKey", WATCHERS))
    rows = [[r["id"], r["name"], lotus.get(r["id"], 0), plants.get(r["id"], 0), seen.get(r["id"], 0)] for r in regions]
    rows.sort(key=lambda row: (-row[2], row[1]))
    write("provinces.csv", ["gadm_id", "name", "lotus", "all_plants", "all_plants_inaturalist"], rows)

    total, kinds = archive.facet(LOTUS, "basisOfRecord")
    _, placed = archive.facet(LOTUS, "basisOfRecord", ("hasCoordinate", "true"))
    write("kinds-of-record.csv", ["kind", "records", "records_with_position"],
          [[kind.lower().replace("_", " "), n, placed.get(kind, 0)] for kind, n in kinds.items()])

    _, sets = archive.facet(LOTUS, "datasetKey")
    _, placed = archive.facet(LOTUS, "datasetKey", ("hasCoordinate", "true"))
    rows = []
    for key, records in sets.items():
        about = archive.get("dataset/" + key)
        title = " ".join(about["title"].split()).replace(chr(0x2013), "-").replace(chr(0x2014), "-")
        rows.append([key, title, about.get("doi", ""), LICENCES[about["license"]], records, placed.get(key, 0)])
    rows.sort(key=lambda row: (-row[4], row[0]))
    write("datasets.csv", ["dataset_key", "title", "doi", "licence", "records", "records_with_position"], rows)

    rows = []
    for place, more in (("Viet Nam", ()), (regions_name(regions, max(lotus, key=lotus.get)),
                                           (("gadmGid", max(lotus, key=lotus.get)),))):
        records, people = archive.facet(LOTUS, "recordedBy", ("datasetKey", WATCHERS), *more)
        rows.append([place, records, len(people), max(people.values())])
    write("people.csv", ["place", "inaturalist_records", "people", "most_records_of_one_person"], rows)

    answer = archive.get("occurrence/search", [
        ("country", "VN"), ("taxonKey", LOTUS), ("datasetKey", SEQUENCES), ("limit", 300)])
    if not answer["endOfRecords"]:
        raise ValueError("more than 300 records of sequences")
    days = {}
    for r in answer["results"]:
        name = re.search(r"\bisolate ([\w.-]+)", r.get("occurrenceRemarks") or "")
        days.setdefault((r.get("eventDate") or "none given", r.get("locality") or "none given"), []).append(
            name and name.group(1))
    write("sequences.csv", ["date", "place", "records", "records_with_a_sample_name", "samples"],
          [[*key, len(v), sum(n is not None for n in v), len(set(v) - {None})]
           for key, v in [*sorted(days.items()), (("all dates", "all places"), sum(days.values(), []))]])

    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  extract/{name}\n" for name in FILES)
    return 0


def regions_name(regions, key):
    return next(r["name"] for r in regions if r["id"] == key)


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(name):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    for name in ("years.csv", "months.csv"):
        print(name)
        for r in read(name):
            if int(r["records"]):
                print("  " + "  ".join(f"{v:>10}" for v in r.values()))
    rows = read("provinces.csv")
    print(f"{len(rows)} provinces, {sum(int(r['lotus']) > 0 for r in rows)} with a lotus record,"
          f" {sum(int(r['lotus']) for r in rows)} lotus records with a province")
    for r in rows:
        print(f"  {r['name']:22} lotus {r['lotus']:>3}  all plants {r['all_plants']:>6}  iNaturalist {r['all_plants_inaturalist']:>6}")
    for name in ("kinds-of-record.csv", "datasets.csv", "people.csv", "sequences.csv"):
        print(name)
        for r in read(name):
            print("  " + "  ".join(r.values()))
    return 0


def main():
    if sys.argv[1:] == ["--summary"]:
        return summary()
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    return download(sys.argv[1])


if __name__ == "__main__":
    sys.exit(main())
