# Furs of the snowshoe hare and the Canada lynx, 1845 to 1935

The extract `extract/furs.csv` has 91 rows, one for each year from 1845 to 1935, and three columns: `year`, `hare_thousand_pelts` and `lynx_thousand_pelts`. The two numbers are thousands of pelts, not thousands of living animals.

## What the numbers are

- The numbers were **read from a printed graph**, not from the books of the fur trade. The page of the course says that the graph is in Odum, *Fundamentals of Ecology*. That graph goes back to the book of MacLulich of 1937. So the second digit after the point is not a measurement.
- The line is **joined from more than one record**. The pelts of the Hudson's Bay Company are the main part. The documentation of the R package `astsa`, which holds the same two series as `Hare` and `Lynx`, warns that the series is a composite and that some lynx numbers are missing in the original.
- A pelt is an animal that a person trapped, skinned and sold. The number depends on the animals and also on the trappers, the prices, the snow and the places that sent furs.

## Counted from the extract on 2026-12-29

- Hares: from 1.80 (1928) to 152.65 (1863), mean 45.4. Lynx: from 3.19 (1919) to 79.35 (1886), mean 28.3.
- A year counts as a peak when it is the highest of the seven years around it. The nine hare peaks are 1853, 1863, 1875, 1886, 1895, 1904, 1912, 1923 and 1933. The nine lynx peaks are 1847, 1856, 1867, 1876, 1886, 1895, 1905, 1914 and 1926.
- The correlation of the lynx of a year with the hares of an earlier year is highest for one year before (0.52) and for two years before (0.50).
- In the plane with hares across and lynx up, the loop of 1918 to 1928 turns anticlockwise. The loop of 1881 to 1889 turns clockwise.
