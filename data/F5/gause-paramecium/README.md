# Two species of Paramecium, separate and together, 25 days

The extract `extract/paramecium.csv` has 100 rows and four columns: `species` (*Paramecium aurelia* or *Paramecium caudatum*), `culture` (`separate` or `together`), `day` (0 and 2 to 25; day 1 has no count) and `individuals`, the number of cells in a sample of 0.5 cubic centimetres.

- The numbers are Table 3 of the appendix of Gause, *The Struggle for Existence* (1934). They were typed from the copy of that table in the R package `gauseR`, object `gause_1934_book_app_t03`. The help page of the package says that they are means of three experiments.
- Each culture had 5 cubic centimetres of a salt solution with bacteria as food, at 26 °C. The solution and the food were new each day. Each day a sample of 0.5 cubic centimetres was counted and thrown away, so a tenth of the cells was lost every day.
- From day 20 one mixed sample was counted for the cultures of a treatment, in place of one sample from each culture.
- By Gause's measurements one *P. aurelia* has 0.39 of the volume of one *P. caudatum* in this medium.

## Counted from the extract on 2026-12-29

- Means of days 16 to 25: *P. aurelia* separate 528, together 341; *P. caudatum* separate 201, together 37.5.
- Curves with a limit, fitted by least squares from a start of 2: *P. aurelia* K = 543 and r = 0.79 per day; *P. caudatum* K = 202 and r = 0.66 per day. With these held fixed, the two numbers of the competition equations that fit the counts together best are 2.36 and 0.39. The typical miss is 31 cells.
