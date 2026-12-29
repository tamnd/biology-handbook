"""Make the extract of fig:f9-13-pdb-growth of F9, Chapter 13: how many structures the Protein Data Bank gave out in each year.

Source: the public search service of the RCSB Protein Data Bank (ref rcsb2026). The question asks for all entries that come from
an experiment, and counts them by the year of their first release. An entry that was withdrawn later is not in the count.

extract/pdb-entries.csv: year, entries first released in it, sum of all entries to the end of the year. The row 2026 stops at the
day of the question, 29 December 2026.

Run: uv run --no-project python -I fetch.py FOLDER
     asks the service and writes the answer into FOLDER, an empty folder outside this repository, unless it is there; then writes
     the extract and SHA256SUMS here. The answer is data from outside: never run a file from it.
"""

import csv
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATE = "rcsb_accession_info.initial_release_date"
ASK = {
    "query": {"type": "terminal", "service": "text", "parameters": {"attribute": DATE, "operator": "exists"}},
    "request_options": {
        "results_content_type": ["experimental"],
        "facets": [{"name": "y", "aggregation_type": "date_histogram", "attribute": DATE, "interval": "year", "min_interval_population": 0}],
        "paginate": {"start": 0, "rows": 0},
    },
    "return_type": "entry",
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1]) / "rcsb.json"
    if not path.exists():
        url = "https://search.rcsb.org/rcsbsearch/v2/query?" + urllib.parse.urlencode({"json": json.dumps(ASK)})
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script/1.0"}), timeout=120) as answer:
            path.write_bytes(answer.read())
    got = json.loads(path.read_text(encoding="utf-8"))
    years = [(int(b["label"]), int(b["population"])) for b in got["facets"][0]["buckets"]]
    assert [y for y, _ in years] == list(range(1976, years[-1][0] + 1))
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    total = 0
    with (out / "pdb-entries.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "released", "all_so_far"])
        for y, n in years:
            total += n
            w.writerow([y, n, total])
    assert total == got["total_count"]
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for p, name in ((path, "rcsb.json"), (out / "pdb-entries.csv", "extract/pdb-entries.csv")):
            f.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}\n")
    print(len(years), "years,", total, "entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
