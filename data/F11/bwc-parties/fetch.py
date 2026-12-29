"""Write the extract of the list of parties of the Biological Weapons Convention for F11, Chapter 12, and check it.

The dates were read on 2026-12-29 from the annex of the United Nations document BWC/MSP/2026/3 (list as of 9 October
2026). A state may leave its papers in London, Moscow and Washington on different days. Each row holds the first day of
signature and the first day of a deposit, and the kind of that first deposit. The returns of the confidence-building
measures were typed from Figure 1 of BWC/MSP/2026/4. The two totals that the first document prints (189 parties, four
states that only signed) agree with the rows.

Run: python fetch.py           writes the files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# state | first signature (empty: none) | first deposit | r ratification, a accession, s succession
PARTIES = """
Afghanistan|1972-04-10|1975-03-26|r; Albania||1992-06-03|a; Algeria||2001-09-28|a; Andorra||2015-03-02|a;
Angola||2016-07-26|a; Antigua and Barbuda||2003-01-29|a; Argentina|1972-08-01|1979-11-27|r; Armenia||1994-06-07|a;
Australia|1972-04-10|1977-10-05|r; Austria|1972-04-10|1973-08-10|r; Azerbaijan||2004-02-26|a;
Bahamas||1986-11-26|a; Bahrain||1988-10-28|a; Bangladesh||1985-03-11|a; Barbados|1973-02-16|1973-02-16|r;
Belarus|1972-04-10|1975-03-26|r; Belgium|1972-04-10|1979-03-15|r; Belize||1986-10-20|s;
Benin|1972-04-10|1975-04-25|r; Bhutan||1978-06-08|a; Bolivia (Plurinational State of)|1972-04-10|1975-10-30|r;
Bosnia and Herzegovina||1994-08-15|s; Botswana|1972-04-10|1992-02-05|r; Brazil|1972-04-10|1973-02-27|r;
Brunei Darussalam||1991-01-31|a; Bulgaria|1972-04-10|1972-08-02|r; Burkina Faso||1991-04-17|a;
Burundi|1972-04-10|2011-10-18|r; Cabo Verde||1977-10-20|a; Cambodia|1972-04-10|1983-03-09|r;
Cameroon||2013-01-18|a; Canada|1972-04-10|1972-09-18|r; Central African Republic|1972-04-10|2018-09-25|r;
Chile|1972-04-10|1980-04-22|r; China||1984-11-15|a; Colombia|1972-04-10|1983-12-19|r; Comoros||2025-02-14|a;
Congo||1978-10-23|a; Cook Islands||2008-12-04|a; Costa Rica|1972-04-10|1973-12-17|r;
Côte d'Ivoire|1972-05-23|2016-03-23|r; Croatia||1993-04-28|s; Cuba|1972-04-12|1976-04-21|r;
Cyprus|1972-04-10|1973-11-06|r; Czechia||1993-04-05|s; Democratic People's Republic of Korea||1987-03-13|a;
Democratic Republic of the Congo|1972-04-10|1975-09-16|r; Denmark|1972-04-10|1973-03-01|r; Dominica||2016-08-01|s;
Dominican Republic|1972-04-10|1973-02-23|r; Ecuador|1972-06-14|1975-03-12|r; El Salvador|1972-04-10|1991-12-31|r;
Equatorial Guinea||1989-01-16|a; Estonia||1993-06-21|a; Eswatini||1991-06-18|a; Ethiopia|1972-04-10|1975-05-26|r;
Fiji|1973-02-22|1973-09-04|r; Finland|1972-04-10|1974-02-04|r; France||1984-09-27|a; Gabon|1972-04-10|2007-08-16|r;
Gambia|1972-06-02|1997-05-07|r; Georgia||1996-05-22|a; Germany|1972-04-10|1983-04-07|r;
Ghana|1972-04-10|1975-06-06|r; Greece|1972-04-10|1975-12-10|r; Grenada||1986-10-22|a;
Guatemala|1972-05-09|1973-09-19|r; Guinea||2016-11-09|a; Guinea-Bissau||1976-08-20|a;
Guyana|1973-01-03|2013-03-26|r; Holy See||2002-01-07|a; Honduras|1972-04-10|1979-03-14|r;
Hungary|1972-04-10|1972-12-27|r; Iceland|1972-04-10|1973-02-15|r; India|1973-01-15|1974-07-15|r;
Indonesia|1972-06-20|1992-02-04|r; Iran (Islamic Republic of)|1972-04-10|1973-08-22|r;
Iraq|1972-05-11|1991-06-19|r; Ireland|1972-04-10|1972-10-27|r; Italy|1972-04-10|1975-05-30|r;
Jamaica||1975-08-13|a; Japan|1972-04-10|1982-06-08|r; Jordan|1972-04-10|1975-05-30|r; Kazakhstan||2007-06-15|a;
Kenya||1976-01-07|a; Kiribati||2025-05-20|a; Kuwait|1972-04-14|1972-07-18|r; Kyrgyzstan||2004-10-15|a;
Lao People's Democratic Republic|1972-04-10|1973-03-20|r; Latvia||1997-02-06|a; Lebanon|1972-04-10|1975-03-26|r;
Lesotho|1972-04-10|1977-09-06|r; Liberia|1972-04-10|2016-11-04|r; Libya|1972-04-10|1982-01-19|r;
Liechtenstein||1991-05-30|a; Lithuania||1998-02-10|a; Luxembourg|1972-04-10|1976-03-23|r;
Madagascar|1972-10-13|2008-03-07|r; Malawi|1972-04-10|2013-04-02|r; Malaysia|1972-04-10|1991-09-06|r;
Maldives||1993-08-02|a; Mali|1972-04-10|2002-11-25|r; Malta|1972-09-11|1975-04-07|r;
Marshall Islands||2012-11-15|a; Mauritania||2015-01-28|a; Mauritius|1972-04-10|1972-08-07|r;
Mexico|1972-04-10|1974-04-08|r; Micronesia (Federated States of)||2024-07-12|a; Monaco||1999-04-30|a;
Mongolia|1972-04-10|1972-09-05|r; Montenegro||2006-06-03|s; Morocco|1972-05-02|2002-03-21|r;
Mozambique||2011-03-29|a; Myanmar|1972-04-10|2014-12-01|r; Namibia||2022-02-25|a; Naoero||2013-03-05|a;
Nepal|1972-04-10|2016-11-04|r; Netherlands (Kingdom of the)|1972-04-10|1981-06-22|r;
New Zealand|1972-04-10|1972-12-13|r; Nicaragua|1972-04-10|1975-08-07|r; Niger|1972-04-21|1972-06-23|r;
Nigeria|1972-07-03|1973-07-03|r; Niue||2018-06-14|a; North Macedonia||1996-12-26|s; Norway|1972-04-10|1973-08-01|r;
Oman||1992-03-31|a; Pakistan|1972-04-10|1974-09-25|r; Palau||2003-02-20|a; Panama|1972-05-02|1974-03-20|r;
Papua New Guinea||1980-10-27|a; Paraguay||1976-06-09|a; Peru|1972-04-10|1985-06-05|r;
Philippines|1972-04-10|1973-05-21|r; Poland|1972-04-10|1973-01-25|r; Portugal|1972-06-29|1975-05-15|r;
Qatar|1972-11-14|1975-04-17|r; Republic of Korea|1972-04-10|1987-06-25|r; Republic of Moldova||2005-01-28|a;
Romania|1972-04-10|1979-07-25|r; Russian Federation|1972-04-10|1975-03-26|r; Rwanda|1972-04-10|1975-05-20|r;
Saint Kitts and Nevis||1991-04-02|a; Saint Lucia||1986-11-26|s; Saint Vincent and the Grenadines||1999-05-13|s;
Samoa||2017-09-21|a; San Marino|1972-09-12|1975-03-11|r; Sao Tome and Principe||1979-08-24|a;
Saudi Arabia|1972-04-12|1972-05-24|r; Senegal|1972-04-10|1975-03-26|r; Serbia||1992-04-27|s;
Seychelles||1979-10-11|a; Sierra Leone|1972-11-07|1976-06-29|r; Singapore|1972-06-19|1975-12-02|r;
Slovakia||1993-01-01|s; Slovenia||1992-04-07|s; Solomon Islands||1981-06-17|s;
South Africa|1972-04-10|1975-11-03|r; South Sudan||2023-02-15|a; Spain|1972-04-10|1979-06-20|r;
Sri Lanka|1972-04-10|1976-11-18|r; State of Palestine||2018-01-09|a; Sudan||2003-10-17|a; Suriname||1993-01-06|a;
Sweden|1974-02-27|1976-02-05|r; Switzerland|1972-04-10|1976-05-04|r; Tajikistan||2005-06-27|a;
Thailand|1973-01-17|1975-05-28|r; Timor-Leste||2003-05-05|a; Togo|1972-04-10|1976-11-10|r; Tonga||1976-09-28|a;
Trinidad and Tobago||2007-07-19|a; Tunisia|1972-04-10|1973-05-18|r; Türkiye|1972-04-10|1974-10-25|r;
Turkmenistan||1996-01-11|a; Tuvalu||2024-06-28|a; Uganda||1992-05-12|a; Ukraine|1972-04-10|1975-03-26|r;
United Arab Emirates|1972-09-28|2008-06-19|r;
United Kingdom of Great Britain and Northern Ireland|1972-04-10|1975-03-26|r;
United Republic of Tanzania|1972-08-16|2019-08-14|r; United States of America|1972-04-10|1975-03-26|r;
Uruguay||1981-04-06|a; Uzbekistan||1996-01-26|a; Vanuatu||2016-09-06|s;
Venezuela (Bolivarian Republic of)|1972-04-10|1978-10-18|r; Viet Nam|1972-04-10|1980-06-20|r;
Yemen|1972-04-26|1979-06-01|r; Zambia||2008-01-15|a; Zimbabwe||1990-11-05|a
"""
KIND = {"r": "ratification", "a": "accession", "s": "succession"}
rows = [item.strip().split("|") for item in PARTIES.replace("\n", " ").split(";")]
rows = [(name, signed, joined, KIND[kind]) for name, signed, joined, kind in rows]

# states that are not parties, as of 9 October 2026
OUTSIDE = [("Egypt", "signed only"), ("Haiti", "signed only"), ("Somalia", "signed only"), ("Syrian Arab Republic", "signed only"),
           ("Chad", "neither signed nor joined"), ("Djibouti", "neither signed nor joined"),
           ("Eritrea", "neither signed nor joined"), ("Israel", "neither signed nor joined")]

# yearly returns of the confidence-building measures, 1987 to 2025
RETURNS = [17, 21, 19, 29, 43, 42, 39, 42, 51, 52, 46, 41, 38, 40, 41, 41, 35, 43, 52, 58, 66, 63, 67, 71, 69, 69, 65, 72, 73, 83,
           78, 80, 83, 86, 94, 99, 106, 113, 122]


def by_year():
    """For each year the number of states that joined in it, and the number of parties at its end."""
    total = 0
    for year in range(1972, 2027):
        new = sum(joined.startswith(str(year)) for _, _, joined, _ in rows)
        total += new
        yield year, new, total


FILES = {
    "extract/parties.csv": (["state", "first_signature", "first_deposit", "kind"], rows),
    "extract/by-year.csv": (["year", "joined", "parties"], list(by_year())),
    "extract/outside.csv": (["state", "status"], OUTSIDE),
    "extract/returns.csv": (["year", "returns"], [(1987 + k, n) for k, n in enumerate(RETURNS)]),
}


def text(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    data = {name: text(*spec) for name, spec in FILES.items()}
    sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items())
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for name, b in data.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == b
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
