"""Make the extracts of the map and of the data lab of F11, Chapter 10: who is a party to the Nagoya Protocol, and what the
certificates of the ABS Clearing-House say.

1. The list of signatures, ratifications and entries into force of the Secretariat of the Convention on Biological Diversity
   (ref nagoyaparties2026).
2. Counts of the certificates of compliance in the ABS Clearing-House, and the public fields of three of them (ref absch2026).
   The search is asked for these fields by name, so no name or address of a person who sent a record comes with the answer.
3. Outlines of countries and one point for each small country, from Natural Earth, public domain (ref naturalearth2024).

extract/parties.csv: one row for each line of the list. status is party, waiting (ratified, not yet in force) or none.
extract/certificates-by-government.csv and certificates-by-year.csv: counts of certificates.
extract/certificates-hidden.csv: in how many certificates a field is marked as confidential.
extract/three-certificates.csv: the public fields of three certificates.
extract/world.csv: rings of the outlines, rounded to a tenth of a degree, with the two-letter code of the country.
extract/small-countries.csv: one point for each country of the list that has no outline in world.csv.

Run: uv run --no-project python -I fetch.py FOLDER
     downloads into FOLDER, a folder outside this repository, unless the files are there; then writes the extracts and
     SHA256SUMS here. The files are data from outside: never run a file from them. Date of the query: 2026-12-29.
"""

import csv
import hashlib
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = "2026-12-29"
INDEX = "https://api.cbd.int/api/v2013/index/select?wt=json&q=schema_s:absPermit+AND+realm_ss:abs"
EARTH = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
HIDDEN = {"receiver": "entitiesToWhomPICGrantedConfidential_b", "subject_matter": "subjectMatterConfidential_b",
          "use": "usagesConfidential_b", "provider": "providersConfidential_b"}
FIELDS = ["uniqueIdentifier_s", "title_EN_s", "date_s", "government_EN_s", "providers_EN_txt", "entitiesToWhomPICGranted_EN_txt",
          "entitiesToWhomPICGrantedCountries_EN_ss", "summary_EN_s", "usages_EN_ss", "url_ss", *HIDDEN.values()]
THREE = (246260, 250244, 264524)
FILES = {
    "parties.html": "https://www.cbd.int/abs/nagoya-protocol/signatories",
    "counts.json": INDEX + "&rows=0&facet=true&facet.limit=200&facet.field=government_EN_s"
                   + "".join("&facet.field=" + f for f in HIDDEN.values()),
    "years.json": INDEX + "&rows=0&facet=true&facet.limit=20000&facet.field=date_s",
    "world.json": EARTH + "ne_110m_admin_0_countries.geojson",
    "small.json": EARTH + "ne_50m_admin_0_countries.geojson",
}
for number in THREE:
    FILES[f"certificate-{number}.json"] = INDEX + f"+AND+_documentId_i:{number}&rows=1&fl=" + ",".join(FIELDS)
POINTS = {"tv": (179.2, -8.5), "tk": (-171.8, -9.2)}   # Tuvalu, missing in the 1:50 million file


def read(folder, name):
    return (folder / name).read_text(encoding="utf-8-sig")


def write(name, head, rows):
    with (HERE / "extract" / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def parties(folder):
    """Rows of the list: code, name, signed, ratified, kind, in force, status."""
    rows = []
    for line in re.split(r'<tr id="[^"]*DRow"', read(folder, "parties.html"))[1:]:
        code = re.search(r"country=([a-z]{2,3})\"", line)
        name = re.search(r'CountryName">([^<]+)</a>', line)
        if not code or not name:
            continue
        cells = {k: (re.search(rf'DAbs{k}"[^>]*>([^<]*)<', line) or [None, ""])[1].strip()
                 for k in ("SignDate", "RatifyDate", "RatifyType", "PartyDate")}
        day = cells["PartyDate"]
        status = "none" if not cells["RatifyDate"] else "party" if day and day <= DAY else "waiting"
        rows.append([code[1], html.unescape(name[1]), cells["SignDate"], cells["RatifyDate"], cells["RatifyType"], day, status])
    return rows


def counts(folder, name, field):
    flat = json.loads(read(folder, name))["facet_counts"]["facet_fields"][field]
    return {k: n for k, n in zip(flat[::2], flat[1::2]) if n}


def outlines(folder):
    for feature in json.loads(read(folder, "world.json"))["features"]:
        code, shape = feature["properties"]["ISO_A2_EH"].lower(), feature["geometry"]
        for polygon in shape["coordinates"] if shape["type"] == "MultiPolygon" else [shape["coordinates"]]:
            yield code, feature["properties"]["NAME"], polygon[0]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        if not (folder / name).exists():
            request = urllib.request.Request(url, headers={"User-Agent": "data-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=240) as answer:
                (folder / name).write_bytes(answer.read())
    (HERE / "extract").mkdir(exist_ok=True)
    rows = parties(folder)
    write("parties.csv", ["code", "name", "signed", "ratified", "kind", "in_force", "status"], rows)
    by = counts(folder, "counts.json", "government_EN_s")
    write("certificates-by-government.csv", ["government", "certificates"], sorted(by.items(), key=lambda p: (-p[1], p[0])))
    years = {}
    for day, n in counts(folder, "years.json", "date_s").items():
        years[day[:4]] = years.get(day[:4], 0) + n
    write("certificates-by-year.csv", ["year_of_issue", "certificates"], sorted(years.items()))
    write("certificates-hidden.csv", ["field", "marked_confidential", "all"],
          [[k, counts(folder, "counts.json", f).get("true", 0), sum(by.values())] for k, f in HIDDEN.items()])
    three = []
    for number in THREE:
        doc = json.loads(read(folder, f"certificate-{number}.json"))["response"]["docs"][0]
        cell = [doc.get(f, "") for f in FIELDS]
        three.append(["; ".join(map(str, v)) if isinstance(v, list) else str(v) for v in cell])
    for row in three:
        row[2] = row[2][:10]
    write("three-certificates.csv", ["certificate", "reference", "date_of_issue", "government", "provider", "receiver",
                                     "country_of_receiver", "subject_matter", "use", "address", "receiver_hidden",
                                     "subject_matter_hidden", "use_hidden", "provider_hidden"], three)
    rings, seen = [], set()
    for k, (code, name, ring) in enumerate(outlines(folder)):
        seen.add(code)
        last = None
        for x, y in (p[:2] for p in ring):
            point = (round(x, 1), round(y, 1))
            if point != last:
                rings.append([k, code, *point])
            last = point
    write("world.csv", ["ring", "code", "longitude", "latitude"], rings)
    middle = {f["properties"]["ISO_A2_EH"].lower(): (f["properties"]["LABEL_X"], f["properties"]["LABEL_Y"])
              for f in json.loads(read(folder, "small.json"))["features"]} | POINTS
    write("small-countries.csv", ["code", "longitude", "latitude"],
          [[r[0], round(middle[r[0]][0], 1), round(middle[r[0]][1], 1)] for r in rows if r[0] not in seen and r[0] in middle])
    for r in rows:
        if r[0] not in seen and r[0] not in middle:
            print("no place on the map:", r[1])
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path in sorted((HERE / "extract").glob("*.csv")):
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  extract/{path.name}\n")
    tally = {s: sum(r[6] == s for r in rows) for s in ("party", "waiting", "none")}
    print(len(rows), "lines", tally, sum(by.values()), "certificates from", len(by), "governments")
    return 0


if __name__ == "__main__":
    sys.exit(main())
