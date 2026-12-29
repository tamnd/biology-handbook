# Yeast in a flask, hour by hour

Nineteen readings of the amount of baker's yeast in one culture, from hour 0 to hour 18. T. Carlson measured them and published them in 1913. The data are for F5, Chapter 4 (`@sec:yeast-in-a-flask` and later sections), which tests the logistic equation on them.

## What was measured

Yeast grew in wort. At each hour a sample was spun in a centrifuge, and the amount of packed yeast was read. The amount goes with the number of cells, but it is no count.

| File | Rows | Columns |
| --- | --- | --- |
| `extract/carlson-yeast.csv` | 19 | `hour`, hours after the first reading; `amount`, amount of yeast in the units of the table |

## Where the numbers come from

We did not open the article of 1913. The rows were typed in from the reprint in the Appendix, Table 4, of Raymond Pearl's *The Biology of Population Growth* (1925), and read twice.

Pearl's table gives the time as "days". Other prints of the same numbers give hours. With hours the yeast doubles in about 1.3 hours at first. With days it would need more than a day, and yeast in wort is much faster. So we read the steps as hours. This reading is ours.

## Main result

Growth for each unit of yeast in an hour is the change in the hour over the mean amount in the hour. The straight line of least squares through the 18 points has the intercept 0.53 per hour and meets zero at 666. A logistic curve fitted to all 19 readings has a mean miss (root of the mean square) of 3.2 units, a curve of Gompertz 14.5 units.

## Limits

- One culture and no repeat. The spread between cultures is not known.
- The unit of the amount is not explained in the reprint.
- The amounts next to each other come from one culture and are not independent.
