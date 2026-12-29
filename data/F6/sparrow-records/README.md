# Records of the tree sparrow in Viet Nam in 2023

Records of the Eurasian tree sparrow, *Passer montanus*, a common bird of towns and villages, from the search of GBIF with the country VN and the year 2023, asked on 2026-12-29. GBIF had 1,344 records. The extract keeps the 1,263 records under CC BY 4.0. The 81 records under CC BY-NC 4.0 are only counted.

Chapter 16 of Volume F6 uses it, and chapters 5 and 7 may take a few rows.

| File | What it holds |
| --- | --- |
| `extract/records.csv` | one row for each record: `gbif_id`, `date`, `province` (as the source wrote it), `count` (birds, may be empty), `basis`, `licence`, `dataset` (key of GBIF) |
| `extract/datasets.csv` | one row for each data set and licence: key, title, DOI, licence, number of records found, and whether they are in the extract |

- Records by month, January to December: 161, 139, 217, 121, 71, 134, 88, 44, 16, 45, 77, 150. This is when people looked and wrote, not when sparrows were there: the birds stay all year.
- 1,241 of the 1,263 records come from one data set, eBird.
- The column `province` has 41 different values, because sources spell a province in different ways and because Viet Nam joined many provinces in 2025. 180 rows have no count of birds.
- There is no name of a person and no exact place. A record is a sighting, not a bird: one bird can be in many records.
- The number changes when the question is asked again on another day, because GBIF grows. The date of the question is part of the data.
