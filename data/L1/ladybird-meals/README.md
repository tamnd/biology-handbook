# Meals of ladybirds in one day

One seven-spot ladybird (*Coccinella septempunctata*) sat in a dish with a known number of aphids for one day. The table gives how many it ate, for six numbers of aphids, two temperatures, two species of aphid and five stages of the ladybird. The data are for Volume L1, Chapter 9, its section on the functional response and its problems.

## How the numbers were made

Altaf and others (2025) took ladybirds that had had no food for 6 hours and put each into a dish 9 cm wide with a leaf and 4, 8, 16, 32, 64 or 128 aphids. After 24 hours they counted the living aphids. There were five replicates of each case. The aphids that were eaten were not replaced.

## File

`extract/ladybird-meals.csv`, 120 rows, one for each case:

| Column | Meaning | Unit |
| --- | --- | --- |
| `aphid` | the species of aphid | |
| `stage` | larva 1 to larva 4, or adult | |
| `temperature_c` | temperature of the chamber | °C |
| `offered` | aphids in the dish at the start | count |
| `eaten_mean` | mean number eaten in one day | count |
| `eaten_se` | standard error of this mean, as printed | count |

## The curves of the chapter

The chapter fits the disc equation of Holling, $E = aNt/(1 + ahN)$ with $t = 1$ day, to the six printed means of the adults with *Lipaphis erysimi*, by least squares with equal weights:

| Temperature | a, per day | h, days | h, minutes |
| --- | --- | --- | --- |
| 25 °C | 1.08 | 0.0064 | 9 |
| 15 °C | 0.95 | 0.041 | 59 |

## Limits

- The equation takes the number of aphids as steady. Here it falls while the ladybird eats. The equation of Rogers allows for this. Fitted to the same means it gives a = 2.7 per day and h = 14 minutes at 25 °C, and a = 1.5 per day and h = 64 minutes at 15 °C. The shape and the order of the two temperatures stay the same.
- The paper prints its own coefficients of the equation of Rogers for the adults: a = 1.746 and h = 0.016 days at 25 °C, a = 0.950 and h = 0.076 days at 15 °C. With these the equation gives fewer meals than the printed means (at 128 aphids 46 and 12, not 74 and 20). We do not know why, so the chapter uses its own fit and says so.
- Only means and standard errors are printed. The counts of single ladybirds are not in the paper.
- A dish has no hiding places and no enemies of the ladybird.

## Get the data again

`mkdir /tmp/ladybird-meals && python3 -I data/L1/ladybird-meals/fetch.py /tmp/ladybird-meals`
