# Shells of quail eggs that cool in air at 12 °C

This data set tells how fast the shells of heated quail eggs cool, one egg by itself and eight eggs together. The measurements are by Miroslav Šálek and Markéta Zárybnická, published with their article in PLoS ONE in 2015. The data are for F5, Chapter 3 (`@sec:tea-cools-by-its-gap`), which tests the law of cooling of Newton on them.

## What was measured

The eggs were fresh eggs of the Japanese quail (*Coturnix japonica*), with no chick inside. They lay in an incubator at 38 °C for 60 minutes, and then stood in air at 12 °C. A thermal camera took pictures. On each picture the authors read the temperature of the shell at nine points of each egg.

- Lone eggs: 17 eggs, each on its own on a tray of foam, with three pictures: at once, after about 530 seconds and after about 1,000 seconds.
- Clutches: two groups of eight eggs in a hollow of a foam tray, with pictures for about 30 minutes. Each group was measured twice. In the arranged clutch the blunt ends of seven eggs point out, with one egg in the middle. In the scattered clutch the sharp ends of six eggs point out. The authors sort the 72 points of a clutch into an outer and an inner part.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/lone-eggs.csv` | one for each egg and picture, 51 | `egg`; `time_s`, seconds after the first picture; `mass_g`, grams; `points`, readings in the mean; `shell_C`, mean temperature of the shell in degrees Celsius |
| `extract/lone-means.csv` | one for each of the three pictures | `time_s`, mean time; `eggs`; `shell_C`, mean over the eggs |
| `extract/clutches.csv` | one for each clutch, arrangement, time and part, 204 | `clutch`; `arrangement`; `time_s`; `position`, outer or inner; `points`, readings in the mean; `shell_C`, mean |

The file of the authors gives numbers for the arrangement and the position (1 and 2) and does not explain them. We read arrangement 1 as arranged, 2 as scattered, position 1 as outer and 2 as inner. This reading agrees with the results of the article: inner parts cool more slowly than outer parts, and arranged clutches more slowly than scattered ones.

## Main result

The straight line of least squares through the logarithm of the gap to 12 °C gives the rate g:

| Eggs | Times | g for each minute | Time in which the gap halves |
| --- | --- | --- | --- |
| 17 lone eggs, mean | 3 | 0.089 | 7.8 min |
| clutch 1, arranged, outer | 28 | 0.040 | 17.3 min |
| clutch 1, arranged, inner | 28 | 0.027 | 25.8 min |
| all eight parts of clutches | 23 or 28 | 0.027 to 0.051 | 13.7 to 25.8 min |

`python3 -I fetch.py --summary` prints these numbers from the extract, with no network.

## Limits

- The camera sees the shell and not the inside of the egg.
- The first picture of the lone eggs shows a shell of 30.7 °C on average and not 38 °C. The shell cooled before the first picture.
- For the lone eggs, the rate between the first two pictures (0.104 for each minute) is larger than the rate between the last two (0.073). So the law with one rate holds only roughly for the shell.
- In clutch 1, arranged, the readings at 1,860 seconds lie about 2 °C below their neighbours, in both parts. The article does not say why. We left them in.
- The eggs of a clutch touch each other. They are not separate measurements.

## Get the data again

```sh
mkdir /tmp/quail-eggs
python3 -I data/F5/quail-eggs/fetch.py /tmp/quail-eggs
```
