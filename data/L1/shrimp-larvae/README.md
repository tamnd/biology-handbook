# Larvae of a grass shrimp in warm, cold, fresh and salty water

This data set tells how many of 18 larvae of the marsh grass shrimp grew up to the postlarval stage in each of 18 kinds of water. The three temperatures were 20, 25 and 30 degrees Celsius, and the six salinities were 5, 10, 15, 20, 25 and 30 grams of salt in each kilogram of water. The data are for Volume L1, Chapter 4, its figure of a niche with two axes and its table to fill by hand.

## Where the numbers come from

Paul Sandifer reared the larvae for a study that was printed in 1973 (`CITATION.md`). The young came from one female that was caught near Wachapreague, Virginia, on 12 June 1970. Each larva had 50 ml of water of its own and new food each day. The paper calls the species *Palaemonetes vulgaris*.

The numbers were read from the printed Appendix Table 1, which gives, for each moult, how many larvae became postlarvae. We added them up for each kind of water. The scan has some faults, so the sums were compared with three other places in the paper:

- the text says that survival was highest at 20 degrees and 20 per mille, with 88.9 percent: 16 of 18;
- the text says that at 5 per mille only two larvae lived, both at 25 degrees;
- the means of Table 2 agree with the sums for the kinds of water that we compared.

## Files

| File | Rows | Columns |
| --- | --- | --- |
| `extract/survivors.csv` | 18, one for each kind of water | `temperature_c`, degrees Celsius; `salinity_per_mille`, grams of salt in a kilogram of water; `larvae`, number at the start; `postlarvae`, number that grew up |

`python3 -I fetch.py --summary` prints the table as shares, with no network.

## Limits

- **One mother.** All larvae are sisters and brothers. Another female can have other young.
- **Few larvae.** One larva more or less moves a share by 6 percent.
- **Only the young.** Adults can bear other water than larvae do.
- **A share that lives is not a population that grows.** The study did not follow the shrimps until they bred.
- **The water was not exact.** The measured means were 20.3, 25.4 and 30.6 degrees.
