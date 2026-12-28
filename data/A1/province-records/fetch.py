"""Ask GBIF how many animal records one province of Viet Nam has, group by group, and write the extract.

The province is Lâm Đồng, by the region filter of GBIF (gadmGid=VNM.37_1). Each request goes to the open occurrence
search with limit=0, so the answer holds counts and no record. A count of species is the number of different values of
speciesKey among the records. The script asks for one answer at a time, waits between two requests, and stops when the
server refuses one. It keeps each answer in a folder that you name, and it does not ask twice for an answer that is
there. The folder must be outside the repository.

The answers are data from outside. The script reads them only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Date of the query: 2026-12-28.
"""

import csv
import hashlib
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.gbif.org/v1/"
PROVINCE = "VNM.37_1"  # Lâm Đồng in the table of regions that GBIF uses
ANIMALS, CHORDATES, BIRDS, INSECTS = 1, 44, 212, 216  # keys of the taxonomy of GBIF
PAUSE = 2  # seconds between two requests
PAGE = 1000  # values of a facet in one answer
LICENCES = {
    "http://creativecommons.org/publicdomain/zero/1.0/legalcode": "CC0 1.0",
    "http://creativecommons.org/licenses/by/4.0/legalcode": "CC BY 4.0",
    "http://creativecommons.org/licenses/by-nc/4.0/legalcode": "CC BY-NC 4.0",
}
FILES = ["phyla.csv", "chordate-classes.csv", "years.csv", "kinds-of-record.csv", "datasets.csv"]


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

    def facet(self, taxon, field):
        """The number of records of a taxon in the province, and the number for each value of the field."""
        values, offset = {}, 0
        while True:
            answer = self.get("occurrence/search", [
                ("gadmGid", PROVINCE), ("taxonKey", taxon), ("limit", 0),
                ("facet", field), ("facetLimit", PAGE), ("facetOffset", offset)])
            page = answer["facets"][0]["counts"] if answer["facets"] else []
            for item in page:
                if item["name"] in values:
                    raise ValueError(f"{field} {item['name']} comes twice for taxon {taxon}")
                values[item["name"]] = item["count"]
            if len(page) < PAGE:
                return answer["count"], values
            offset += PAGE

    def group(self, taxon, field, part):
        """A row for each phylum or class: key, name, records, records with a species name, species."""
        total, counts = self.facet(taxon, field)
        rows = []
        for key, records in counts.items():
            again, species = self.facet(int(key), "speciesKey")
            if again != records:
                raise ValueError(f"taxon {key} has {records} records in one answer and {again} in another")
            rows.append([int(key), self.get("species/" + key)["canonicalName"], records, sum(species.values()),
                         len(species)])
        rows.sort(key=lambda row: (-row[2], row[1]))
        _, species = self.facet(taxon, "speciesKey")
        rest = [total - sum(r[2] for r in rows), sum(species.values()) - sum(r[3] for r in rows),
                len(species) - sum(r[4] for r in rows)]
        if rest[0]:
            rows.append(["", f"no {part} given"] + rest)
        rows.append([taxon, "all", total, sum(species.values()), len(species)])
        return rows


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


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    archive = Archive(folder)
    head = ["gbif_key", "name", "records", "records_with_species", "species"]
    write("phyla.csv", head, archive.group(ANIMALS, "phylumKey", "phylum"))
    write("chordate-classes.csv", head, archive.group(CHORDATES, "classKey", "class"))

    birds, birds_by_year = archive.facet(BIRDS, "year")
    insects, insects_by_year = archive.facet(INSECTS, "year")
    years = sorted(int(y) for y in set(birds_by_year) | set(insects_by_year))
    rows = [[y, birds_by_year.get(str(y), 0), insects_by_year.get(str(y), 0)] for y in range(years[0], years[-1] + 1)]
    rows.append(["no year", birds - sum(birds_by_year.values()), insects - sum(insects_by_year.values())])
    write("years.csv", ["year", "birds", "insects"], rows)

    kinds = [archive.facet(taxon, "basisOfRecord")[1] for taxon in (ANIMALS, BIRDS, INSECTS)]
    rows = [[kind.lower().replace("_", " ")] + [k.get(kind, 0) for k in kinds] for kind in kinds[0]]
    write("kinds-of-record.csv", ["kind", "animals", "birds", "insects"], rows)

    rows = []
    for key, records in archive.facet(ANIMALS, "datasetKey")[1].items():
        about = archive.get("dataset/" + key)
        title = " ".join(about["title"].split()).replace(chr(0x2013), "-").replace(chr(0x2014), "-")
        rows.append([key, title, about.get("doi", ""), LICENCES[about["license"]], records])
    rows.sort(key=lambda row: (-row[4], row[0]))
    write("datasets.csv", ["dataset_key", "title", "doi", "licence", "records"], rows)

    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  extract/{name}\n" for name in FILES)
    return 0


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        sums = dict(line.split()[::-1] for line in f)
    for name in FILES:
        if sums["extract/" + name] != digest(name):
            print(f"fetch.py: extract/{name} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    tables = {name: read(name) for name in ("phyla.csv", "chordate-classes.csv")}
    animals = tables["phyla.csv"][-1]
    for name, rows in tables.items():
        print(name)
        for r in rows:
            print(f"  {r['name']:20} {int(r['records']):7} records {100 * int(r['records']) / int(animals['records']):6.2f} %"
                  f" {int(r['species']):6} species {100 * int(r['species']) / int(animals['species']):6.2f} %")
    years = read("years.csv")
    for group in ("birds", "insects"):
        total = sum(int(r[group]) for r in years)
        dated = [(int(r["year"]), int(r[group])) for r in years if r["year"] != "no year"]
        print(f"{group}: {total} records, first year {min(y for y, n in dated if n)},"
              f" {sum(n for y, n in dated if y < 2000)} before 2000, {sum(n for y, n in dated if y >= 2010)} from 2010 on,"
              f" {total - sum(n for _, n in dated)} with no year, most in {max(dated, key=lambda d: d[1])}")
    for r in read("kinds-of-record.csv"):
        print(f"  {r['kind']:20} animals {r['animals']:>7} birds {r['birds']:>7} insects {r['insects']:>6}")
    datasets = read("datasets.csv")
    print(f"{len(datasets)} data sets")
    for licence in LICENCES.values():
        held = [int(r["records"]) for r in datasets if r["licence"] == licence]
        print(f"  {licence:12} {len(held):3} data sets {sum(held):7} records")
    for r in datasets[:5]:
        print(f"  {int(r['records']):7} {r['title']}  {r['licence']}")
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
