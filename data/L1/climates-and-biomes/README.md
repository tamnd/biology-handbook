# Climates and biomes

This data set joins the rain and the temperature of 4,608 weather stations with the biome that stands on a map at each place. It also gives a rough map of the biomes, the mean rain over land at each latitude, and the twelve months of eight places. The data are for Volume L1, Chapter 2: the map and the plot of the biomes, the curve of rain by latitude, the climate diagrams, and the data lab (`lab:l1-02-draw-your-climate`).

Date of the download: 2026-12-29.

## What was asked

- **Stations.** The climate normals 1991 to 2020 of the World Meteorological Organization give the mean rain and the mean temperature of each month. We kept each station that has both yearly values and that lies inside a polygon of the map of ecoregions.
- **Biomes.** The map of ecoregions of 2017 has 14 biomes. We read it at each station and at the middle of each square of 1 degree, and joined the 14 into nine groups (see below).
- **Rain by latitude.** PREC/L is a grid of rain over land, made from rain gauges. We took its mean year of 1991 to 2020 and averaged the land squares in bands of 5 degrees.
- **Đồng Hới.** The file of the WMO has no station of Viet Nam. The rain of Đồng Hới comes from GHCN-Monthly, and its temperature from the daily means of GHCN-Daily.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/stations.csv` | 4,608, one for each station | `station`, `country`, `lat`, `lon` (degrees), `height_m` (metres), `t_c` (mean of the year, °C), `rain_mm` (sum of the year, mm), `biome` (number of the map), `group` (1 to 9) |
| `extract/biome-grid.txt` | 180 lines from north to south, each with 360 signs from 180° W to 180° E | A digit is the group of the square, `x` is rock and ice, 0 is sea, lake or no biome |
| `extract/rain-by-latitude.csv` | 29, one for each band of 5 degrees | `lat_mid` (degrees), `squares` (land squares), `rain_mm` (mm in a year) |
| `extract/chosen-months.csv` | 96, twelve for each of eight places | `station`, `country`, `lat`, `lon`, `height_m`, `month`, `rain_mm`, `t_c`, `source` |

The nine groups, with the numbers of the 14 biomes in brackets:

| Group | Name in the chapter | Stations | One tenth, middle and nine tenths of temperature, °C | The same of rain, mm |
| --- | --- | --- | --- | --- |
| 1 | tropical rainforest (1, 14) | 537 | 17.9, 25.6, 27.9 | 1,074, 1,833, 3,264 |
| 2 | dry tropical forest (2, 3) | 147 | 20.4, 27.1, 28.1 | 742, 1,325, 2,241 |
| 3 | savanna (7, 9) | 341 | 18.9, 25.4, 29.1 | 418, 971, 1,588 |
| 4 | desert (13) | 438 | 6.0, 17.5, 27.1 | 49, 170, 433 |
| 5 | Mediterranean shrubland (12) | 439 | 13.3, 17.0, 19.8 | 279, 502, 858 |
| 6 | temperate grassland (8, 10) | 659 | 2.4, 9.8, 18.6 | 249, 428, 1,108 |
| 7 | temperate forest (4, 5) | 1,653 | 6.3, 10.3, 15.8 | 527, 761, 1,361 |
| 8 | northern conifer forest (6) | 318 | -2.2, 2.5, 5.4 | 383, 604, 816 |
| 9 | tundra (11) | 76 | -10.4, -0.2, 6.2 | 222, 556, 1,552 |

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

## Limits

- **Stations follow people.** They stand in towns and at airports. Many stand in Europe and few in tropical forest. A station can lie in a valley while the biome of the map covers the hills.
- **The map shows what would grow there,** as its makers judged it. It does not show the fields and the towns of today.
- **One square of 1 degree** is about 111 km wide at the equator. A small patch, such as a mangrove, is lost in it. The groups 1, 2, 3, 6 and 7 join biomes that a finer map keeps apart: mangroves with rainforest, for example, and conifer forest of mild lands with forest of broad leaves.
- **Gauges miss places.** PREC/L fills land without gauges from its neighbours. We left out Antarctica, where nearly all values are filled in this way.
- **Đồng Hới has gaps.** The rain of each month is a mean of 23 to 26 years, not of 30. A trace of rain counts as 0. A month of temperature needs at least 20 days.

## Get the data again

```sh
mkdir /tmp/climates-and-biomes
python3 -I data/L1/climates-and-biomes/fetch.py /tmp/climates-and-biomes
uv run --no-project --with numpy --with scipy --with pyshp --with shapely \
  python -I data/L1/climates-and-biomes/extract.py /tmp/climates-and-biomes
```

`fetch.py` asks for six files, one at a time, about 160 MB in all, and needs only the standard library. `extract.py` needs four other packages, reads the files, and writes the extract and `SHA256SUMS`.
