# Plant species in 240 squares of aspen land

One table, `extract/species-area.csv`, 19 rows and 3 columns: Table 1 of H. A. Gleason, "On the relation between species and area", Ecology 3 (1922), page 160. Gleason had the plants of 240 squares of 1 m by 1 m in the treeless parts of the aspen land of northern Michigan. The squares were put together in groups of 1 to 240, and the table gives the mean number of species of vascular plants in a group.

Chapter 5 of Volume F6 uses it.

| Column | What it holds |
| --- | --- |
| area_m2 | the number of squares in a group, so the area in square metres |
| species_contiguous | mean number of species in groups of squares that lie side by side (squares 1 to 10, 11 to 20 and so on) |
| species_scattered | mean number of species in groups of squares that lie far apart (squares 1, 11, 21 and so on) |

The table was typed from the image of the page, and compared with the text that a machine had read from the image. The machine had read 30 of the 38 numbers of species as they stand on the page; the other 8 were read again on the image. The decimals are those of the paper. The columns with the "exponential ratio" of the paper are left out, because they can be computed.

What the paper says about the place: the 240 squares hold 27 species together. The whole tract covers not less than 25 square kilometres and has fewer than 100 species, about 80 as far as was known.

The groups are nested, so the rows are not independent. No interval should be computed from the line.

`python3 -I fetch.py --count` prints the line of least squares through the logarithms.

| Column | Rows | Slope | Start (natural logarithm) | Species at 25 square kilometres on the line |
| --- | --- | --- | --- | --- |
| species_contiguous | 19 | 0.3334 | 1.5590 | 1,390.7 |
| species_scattered | 19 | 0.3109 | 1.8615 | 1,283.3 |
