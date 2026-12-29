# How to cite the data

Secretariat of the Convention on Biological Diversity. "Parties to the Nagoya Protocol". https://www.cbd.int/abs/nagoya-protocol/signatories

Secretariat of the Convention on Biological Diversity. "Access and Benefit-sharing Clearing-House", internationally recognized certificates of compliance. https://absch.cbd.int/en/

Natural Earth, Admin 0 countries, 1:110 million. https://www.naturalearthdata.com/

Biology 3.0, data set `F11/nagoya-parties`, made on 2026-12-29 from the three sources. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| nagoyaparties2026 | the date of signature, of the instrument and of entry into force for each of 198 lines | `parties.csv`, all 198 rows |
| absch2026 | the number of certificates by government, by year of issue and by field marked confidential | `certificates-by-government.csv`, 37 rows; `certificates-by-year.csv`, 17 rows; `certificates-hidden.csv`, 4 rows |
| absch2026 | the public fields of three certificates | `three-certificates.csv`, 3 rows |
| naturalearth2024 | the borders of the countries, rounded to a tenth of a degree, and one point for each small country | `world.csv`, all rows; `small-countries.csv`, 31 rows |

Two years of issue in `certificates-by-year.csv` cannot be right and stand as the source gives them: one certificate of "2008", before the Protocol existed, and one of "2424". They are most likely errors of typing.
