# Records of the yellow-vented bulbul and of all birds, by squares of one degree

This data set tells, for each square of 1 degree in mainland Southeast Asia, how many records of birds and how many of one bird GBIF holds, how much of the square is land, and what climate its middle has. The data are for Volume L1, Chapter 4, its map of the bulbul and its lab "Where is it on the map?".

## What was asked

- **Window:** 8 to 24 degrees north and 97 to 110 degrees east, 208 squares.
- **Records:** the occurrence search of GBIF on 2026-12-29, for the class Aves (key 212) and for the yellow-vented bulbul, *Pycnonotus goiavier* (key 2486144), of the years 2005 to 2024, with coordinates and with no known fault of the place. The search was asked with `limit=0`: an answer holds a count and no record.
- **Climate:** the parameters `T2M` and `PRECTOTCORR` of the climatology of NASA POWER, January 2001 to December 2025, at the middle of each square with land.
- **Land:** the land polygons of Natural Earth, 1:50 million. The share of land of a square is the share of 400 points in it that lie on land.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/cells.csv` | 208, one for each square | `south` and `west`, the southern and western side in degrees; `land_share`, 0 to 1; `area_km2`, the area of the whole square; `bird_records`; `bulbul_records`; `coldest_month_c`, mean temperature of the coldest month; `rain_mm_per_year`; the last two are empty for squares without land |
| `extract/coast.csv` | points of the coast, cut at the window | `ring`, `longitude`, `latitude` |

## Main result

A land square here is a square with at least half land. There are 144, with 1,693,731 square kilometres.

| Land squares | Number | Area (square kilometres) |
| --- | --- | --- |
| Bulbul recorded | 94 | 1,119,803 |
| No bulbul, at least 1,072 records of birds | 27 | 310,228 |
| No bulbul, fewer records of birds | 23 | 263,700 |

In half of the 94 squares the bulbul makes up more than 0.28 percent of the bird records. With this share a square needs 1,072 records of birds before three records of the bulbul are expected. `python3 -I fetch.py --summary` prints the counts by the number of bird records, with no network.

## Limits

- **Records are not birds.** One bird seen on ten days can give ten records.
- **Records come in clumps.** People go to the same garden again and again, so 1,000 records are worth fewer than 1,000 separate looks.
- **One species or two.** Some lists of birds split this bulbul. GBIF kept it as one species on the day of the query.
- **Large squares.** A square of 1 degree holds about 12,000 square kilometres, with valleys and mountains in it. The climate is that of its middle, from a coarse model.
- **The counts change.** GBIF grows each day. A new query gives other numbers.

## Get the data again

`python3 -I fetch.py FOLDER` asks GBIF, NASA POWER and Natural Earth, one question at a time, keeps the answers in FOLDER, and writes the two files and `SHA256SUMS`. It takes about half an hour.
