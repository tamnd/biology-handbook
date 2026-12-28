# Licence of the data

The extract holds counts of records, made by the search of GBIF, and the titles, DOIs and licences of the data sets behind them. It holds no record and no place of a record. A count is a fact.

What the pages of GBIF say, read by an agent on the date below:

- Each data set in GBIF has one of three licences. The column `licence` of `extract/datasets.csv` gives the licence that GBIF shows for each data set (https://api.gbif.org/v1/dataset/ and the key). A single record can have a licence of its own, so the counts by licence in `extract/parts.csv` differ a little from this table (https://data-blog.gbif.org/post/gbif-occurrence-license-processing/).

| Licence of the data set | Data sets | Records, Ho Chi Minh City | Records, Bristol | Records, orange-tip |
| --- | --- | --- | --- | --- |
| CC0 1.0 | 70 | 614 | 12,022 | 2,902 |
| CC BY 4.0 | 267 | 28,518 | 469,041 | 230,380 |
| CC BY-NC 4.0 | 204 | 11,637 | 1,812,647 | 550,222 |

- The course "Introduction to GBIF" (https://docs.gbif.org/course-introduction-to-gbif/en/data-publisher-visibility-and-recognition.html) quotes the data user agreement: users must publicly acknowledge the data publishers, "following the scientific convention of citing sources", with the DOI of the data sets where this fits. They must also follow the licence of each publisher.
- We found no sentence about counts on these pages. The careful reading is to treat the counts as a use of the data: name GBIF, the date and the data sets, and do not sell the counts. The handbook does this in `CITATION.md`.

Not read: the terms of use (https://www.gbif.org/terms) and the citation guidelines (https://www.gbif.org/citation-guidelines). The site refused both pages to the agent (HTTP 403) on 2026-12-28. **A person must read these two pages before a release** and write the date here.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).

licence_checked_on: 2026-12-28 (in part, see "Not read")
