# The people of the United States, and the curve of 1920 that foretold them

The census of the United States from 1790 to 2020, next to the logistic curve that Raymond Pearl and Lowell Reed printed in 1920. They fitted the curve to the counts of 1790 to 1910. The data are for F5, Chapter 4 (`@sec:forecasts-that-failed`).

## File

| File | Rows | Columns |
| --- | --- | --- |
| `extract/us-census.csv` | 24, one for each census | `year`; `people_thousand`, people counted, in thousands; `curve_thousand`, the printed curve in the same year, in thousands; `part`, fit for the years up to 1910 and later for the years after |

## Where the numbers come from

- 1790 to 1910: the table in the article of Pearl and Reed, 1920, read at PubMed Central. The country grew in area during that time. The authors use the counts as they are.
- 1920 to 1950: the count of the 48 states and the District of Columbia.
- 1960 to 2020: the count of the 50 states and the District of Columbia, minus Alaska and Hawaii, so that the area stays the same as in 1920 to 1950. `fetch.py` holds the three counts for each year.

We could not open the pages of the Census Bureau. The numbers from 1920 on were read in the list of Wikipedia that gives each state in each census. For 1970 another page of Wikipedia gives a total that is larger by 180,105, a later correction. The chapter prints millions with one decimal, and with the correction 1970 would be 202.3 and not 202.1.

## Main result

The curve has its ceiling at 197,274,000 people. The counts of 1920 to 1950 lie within 4 percent of the curve. The count of 1960 lies 12 percent above it. The count of 1970 is the first one above the ceiling, and that of 2020 lies 73 percent above the curve.

`curve_thousand` agrees with the values in the article for 1790, 1850 and 1910, through which the authors drew the curve.
