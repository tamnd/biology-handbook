"""Make extract/vietnam-malaria.csv: cases of malaria and deaths from malaria in Viet Nam, 2000 to 2025, one row for each year.

Source: the Global Health Observatory of the World Health Organization (ref whogho2026malaria), three indicators for the country VNM:
    MALARIA_TOTAL_CASES   presumed and confirmed cases
    MALARIA_CONF_CASES    confirmed cases
    MALARIA_TOTAL_DEATHS  deaths
Read on 2026-12-28 from https://ghoapi.azureedge.net/api/<indicator>?$filter=SpatialDim eq 'VNM'

Run: python -I fetch.py
     asks the server three times, with a pause, and writes the extract and SHA256SUMS here. The rows are totals of a country.
"""

import csv
import hashlib
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLUMNS = {"cases": "MALARIA_TOTAL_CASES", "confirmed_cases": "MALARIA_CONF_CASES", "deaths": "MALARIA_TOTAL_DEATHS"}


def read(indicator):
    query = urllib.parse.urlencode({"$filter": "SpatialDim eq 'VNM'"}, quote_via=urllib.parse.quote)
    request = urllib.request.Request(f"https://ghoapi.azureedge.net/api/{indicator}?{query}", headers={"User-Agent": "research-script/1.0"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        rows = json.load(answer)["value"]
    time.sleep(2)
    return {row["TimeDim"]: int(row["NumericValue"]) for row in rows}


def main():
    table = {name: read(indicator) for name, indicator in COLUMNS.items()}
    out = HERE / "extract" / "vietnam-malaria.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", *COLUMNS])
        for year in sorted(table["cases"]):
            w.writerow([year, *(table[name].get(year, "") for name in COLUMNS)])
    (HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/vietnam-malaria.csv\n", encoding="utf-8")


if __name__ == "__main__":
    main()
