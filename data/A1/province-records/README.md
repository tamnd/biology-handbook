# Animal records of one province: Lâm Đồng

This data set tells how many records of animals GBIF holds for one province of Viet Nam, by phylum, by class for the chordates, and by year for birds and insects. GBIF is an open archive that joins the records of museums, projects and people who watch animals. The data are for the data lab of A1, Chapter 16 (`lab:a1-16-records-of-a-province`).

Date of the query: 2026-12-28. The numbers change each day, because people send new records. A new run gives other numbers, so the text says the date.

## What was asked

The filter for the province is `gadmGid=VNM.37_1`, the region Lâm Đồng in the table of regions of GBIF. The filter works. In this table Đắk Nông and Bình Thuận are provinces of their own. So the area is the province with its border before 2025, when Lâm Đồng was joined with Bình Thuận and Đắk Nông (Resolution 202/2025/QH15 of the National Assembly, 12 June 2025). A record counts only when it has a position on the map.

Each request goes to the open occurrence search with `limit=0`. The answer is a count and holds no record. The number of species is the number of different species names among the records. A name of a subspecies counts for its species.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/phyla.csv` | one for each phylum with a record, the records with no phylum, and all animals | `gbif_key`, the number of the group in the taxonomy of GBIF; `name`; `records`; `records_with_species`, the records that name a species; `species`, the number of different species |
| `extract/chordate-classes.csv` | one for each class of the chordates, the records with no class, and all chordates | the same |
| `extract/years.csv` | one for each year from 1918 to 2026, and one for the records with no year | `year`, the year in which the animal was seen or caught; `birds` and `insects`, records |
| `extract/kinds-of-record.csv` | one for each kind of record | `kind`; `animals`, `birds`, `insects`, records |
| `extract/datasets.csv` | one for each of the 154 data sets behind the records | `dataset_key`, `title`, `doi`, `licence`, `records` |

All columns of numbers are counts and have no unit. A dash in a title is written as a hyphen.

## Main result

| Group | Records | Share of the records | Species | Share of the species |
| --- | --- | --- | --- | --- |
| All animals | 148,919 | 100 % | 1,820 | 100 % |
| Chordates | 145,297 | 97.6 % | 807 | 44.3 % |
| of these, birds | 140,595 | 94.4 % | 480 | 26.4 % |
| Arthropods | 3,491 | 2.3 % | 964 | 53.0 % |
| of these, insects | 3,031 | 2.0 % | not counted | not counted |
| Molluscs | 75 | 0.05 % | 31 | 1.7 % |
| Annelids | 22 | 0.01 % | 14 | 0.8 % |

- Birds have 94 of each 100 records. The next classes of the chordates are mammals (1,889 records, 117 species), lizards and snakes (1,041 and 102) and amphibians (974 and 67).
- Arthropods have 2 of each 100 records but more species than the chordates. A bird species has 293 records on average, and an arthropod species has 4.
- Four more phyla have a record: flatworms 8, tardigrades 7, cnidarians 2 and roundworms 1. The other phyla have none. Sponges, for example, have no record here, and this does not show that no sponge lives in the fresh water of the province.
- One data set of bird watchers, eBird, gives 131,780 records. This is 88 percent of all animal records.
- 97 percent of the records are observations by people (144,937). Specimens in collections are 2 percent (3,150).
- The bird records grow from 637 in 2003 to 2,158 in 2010 and 35,777 in 2025. The insect records grow from 22 in 2003 to 437 in 2025. Only 4,028 bird records and 157 insect records are older than 2000.

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

## Limits

- **Records follow people, and not animals.** Many people watch birds, have a book with pictures of all birds of the country, and send lists from a telephone. Few people name a roundworm. The number of records of a group tells how often people looked at it and could name it.
- **A record is not an animal.** One bird on a famous path can give a record to each person who saw it. A record can also stand for a flock.
- **No record does not mean no animal.** It means that nobody sent a record with a position.
- **More records in later years do not mean more birds.** They mean more people with a telephone, and more collections that put their labels on the net.
- **The last year is not complete.** There are 1,273 bird records for 2026. We do not know the reason. A large data set can reach GBIF months after the birds were seen.
- **The number of species depends on the number of records.** With more records, the list of species of a poorly known group grows. So the shares of the species are not the shares of the species that live in the province.
- **Some records have no group.** The taxonomy that the search uses has no class for ray-finned fishes, so they stand under "no class given" (715 records). A look at the orders on the same day showed that at least 706 of these are ray-finned fishes, most of them of the order of the carps.
- **Names can be wrong.** We did not check a name. A captive animal can have a record too: all 47 records of crocodiles are of one species, and the data do not tell whether they were wild.

## Get the data again

```sh
mkdir /tmp/province-records
python3 -I data/A1/province-records/fetch.py /tmp/province-records
```

The script makes about 190 requests, one at a time, with a pause of 2 seconds before each. It took ten minutes. It keeps each answer in the folder and stops when the server refuses a request.
