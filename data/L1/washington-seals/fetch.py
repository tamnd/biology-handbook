"""Write the extract for the figures and problems of L1, Chapter 7: harbour seals (Phoca vitulina) counted from the air in
two regions of Washington State, USA.

The rows were typed from Table 1 of Huber and Laake, "Trends and Status of Harbor Seals in Washington State: 1978-99",
AFSC Quarterly Report, October to December 2002, page 5 (refs/huber2002.yaml). A row holds:

- `region`: San Juan Islands or Coastal Estuaries, two of the seven regions of the table.
- `year`: the year of the survey, in the season of the pups.
- `seals_ashore`: the average count of seals out of the water. Seals in the water are not in it.

A year without a survey has no row.

Run: python3 -I fetch.py           writes extract/counts.csv, then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and writes nothing
     python3 -I fetch.py --raw     downloads the report and compares its checksum
The script needs only the Python standard library. The report was read on 2026-12-29.
"""

import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "extract/counts.csv"
OUT, SUMS = os.path.join(HERE, NAME), os.path.join(HERE, "SHA256SUMS")
REPORT = "https://apps-afsc.fisheries.noaa.gov/Quarterly/ond2002/ond02feature.pdf"
REPORT_SHA256 = "feb2bb1eba66f58fc0d8b883c590c060dc7e57df2947bc31219bc62087d9fe82"

SAN_JUAN = {1978: 852, 1983: 1688, 1984: 2308, 1985: 1859, 1986: 2193, 1987: 2179, 1988: 2847, 1989: 2884, 1990: 3157,
            1991: 3510, 1992: 3640, 1993: 4524, 1994: 4529, 1995: 4852, 1996: 5330, 1997: 4277, 1998: 4441, 1999: 3588}
COAST = {1975: 1694, 1976: 1742, 1977: 2082, 1978: 2570, 1980: 2864, 1981: 4408, 1982: 5197, 1983: 4416, 1984: 4203,
         1985: 6008, 1986: 4807, 1987: 7600, 1988: 6796, 1989: 6475, 1991: 8681, 1992: 7761, 1993: 8161, 1994: 5786,
         1995: 6492, 1996: 7191, 1997: 7643, 1999: 7117}


def main():
    if "--raw" in sys.argv:
        with urllib.request.urlopen(REPORT, timeout=120) as answer:
            same = hashlib.sha256(answer.read()).hexdigest() == REPORT_SHA256
        print("The report is the file that was read." if same else "The report has changed.")
        return 0 if same else 1
    if "--check" not in sys.argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as f:
            f.write("region,year,seals_ashore\n")
            for region, rows in (("San Juan Islands", SAN_JUAN), ("Coastal Estuaries", COAST)):
                f.writelines(f"{region},{year},{n}\n" for year, n in rows.items())
    with open(OUT, "rb") as f:
        line = f"{hashlib.sha256(f.read()).hexdigest()}  {NAME}\n"
    if "--check" in sys.argv:
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line
        print("The extract is as it was written." if same else "The extract has changed.")
        return 0 if same else 1
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
