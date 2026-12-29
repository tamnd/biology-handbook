# Penguins of the Palmer Archipelago

One table, `extract/penguins-raw.csv`, 344 rows and 17 columns, as the authors gave it. One row is one adult penguin at one nest in one season. The birds were measured on three islands near Palmer Station, Antarctica, in three southern summers from 2007 to 2009, by K. B. Gorman and the Palmer Station Long Term Ecological Research programme.

The chapters 7, 10, 14 and 15 of Volume F6 use it. Its faults are part of the lesson, so nothing is repaired here.

| Column | What it holds |
| --- | --- |
| studyName | the season of the field work: PAL0708, PAL0809 or PAL0910 |
| Sample Number | the number of the sample within a species |
| Species | common name and scientific name in one cell: 152 Adelie, 68 chinstrap, 124 gentoo |
| Region, Island | Anvers; Biscoe (168 rows), Dream (124) and Torgersen (52) |
| Stage | the same words in all rows |
| Individual ID | a nest and an adult, such as N1A1. There are 190 different values in 344 rows, so it does not name one bird |
| Clutch Completion | Yes or No |
| Date Egg | year-month-day |
| Culmen Length (mm), Culmen Depth (mm) | length and depth of the ridge of the beak, in millimetres; 2 rows have NA |
| Flipper Length (mm) | millimetres, whole numbers; 2 rows have NA |
| Body Mass (g) | grams, in steps of 25 or 50; 2 rows have NA |
| Sex | MALE 168, FEMALE 165, NA 11 (from DNA in the blood) |
| Delta 15 N (o/oo), Delta 13 C (o/oo) | isotopes in the blood; 14 and 13 rows have NA |
| Comments | free text; 290 rows have NA |

A missing value is written `NA`. The stage "Adult, 1 Egg Stage" has a comma inside quotes, so cutting a line at each comma gives a wrong column.

The counts and means below come from `python3 -I fetch.py --count`, over the 342 rows with flipper length and body mass.

| Species | Rows | Mean flipper length (mm) | Mean body mass (g) | Line of mass on flipper length (g for each mm) |
| --- | --- | --- | --- | --- |
| Adelie | 151 | 189.95 | 3,700.66 | 32.83 |
| Chinstrap | 68 | 195.82 | 3,733.09 | 34.57 |
| Gentoo | 123 | 217.19 | 5,076.02 | 54.62 |
| All together | 342 | 200.92 | 4,201.75 | 49.69 |
