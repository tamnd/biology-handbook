# boston

The simulation of F9, Chapter 12. In Boston in 1721 and 1722, 6 of 280 people who were inoculated against smallpox died. Of 5,759 people who had smallpox in the usual way, 844 died. Is the difference luck?

## The model

Together there are 6,039 people and 850 deaths. The program supposes that the inoculation changed nothing. Then the group of 280 is a group like any other. So the program deals the 850 deaths to the 6,039 people at random and counts how many fall on the 280. It does this 10,000 times.

This is history and not medical advice. The program knows two groups and their deaths, and nothing about how the inoculation was done.

## What the answer does not say

The two groups were not made by lot. The inoculated people came because they wanted to, or because somebody brought them. They could be younger, richer or better nursed than the others. So the program answers "is it luck?" and not "is it the inoculation?".

## Run

```sh
cd sims
go run ./F9/boston -out F9/boston/out
```

Flags, the numbers that you may change: `-inoculated` (280); `-died` (6), the deaths among them; `-usual` (5759), the people who had smallpox in the usual way; `-usual-died` (844), the deaths among them; `-deals` (10000), how many times the deaths are dealt; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the deals as bars, and the result in words.
- `deals.csv`: how many deals gave each number of deaths, and how many you expect.
- `summary.json`: the main numbers.

The group of 280 gets 39.40 deaths in the mean. The exact mean is 280 x 850 / 6039 = 39.41, with a standard deviation of 5.68. The smallest number in 10,000 deals is 20, and the largest is 65. No deal gives 6 deaths or fewer. The exact chance of this is about 1 in 440,000,000,000. So luck is no good explanation of the table.

## The number 280

All the counts are in Zabdiel Boylston's book of 1726. He took 5,759 and 844 from a print of the time. For the inoculated people his table has 244 of his own and 36 of two other doctors, 280 together, with 6 deaths. A study of 2008 counts 282 people, and some later histories give 247. The answer is the same with each number: with `-inoculated 247` the chance is about 1 in 6,100,000,000, and with `-inoculated 282` about 1 in 570,000,000,000.

## Tests

- 850 deaths among 6,039 people give a group of 280 a mean of 39.41 deaths with a standard deviation of 5.68 (the hypergeometric distribution). In 40,000 deals the mean and the variance agree within 4 standard errors. With new seeds, a correct program fails about once in 8,000 times.
- The exact chances agree with fractions of whole numbers for 0 to 60 deaths, and all chances add up to 1.
- A town of 5 people with 2 deaths and a group of 2 has the shares 3, 6 and 1 of 10, which you can count by hand.
- No death is lost: when the group is the whole town, it gets all 850.

## Things to change

- Run it with `-inoculated 25 -died 1`. This is a group about a tenth as large. Now 992 of 10,000 deals give 1 death or none, so luck could explain it. A small group can hide a large difference.
- Run it with `-died 30`. Now 382 of 10,000 deals give 30 deaths or fewer.

## What the model leaves out

- The people who had smallpox in the usual way are all people who fell ill. Those who never caught it are not in the table.
- Boylston writes that the inoculation gave no smallpox to 6 people, because they had had it before. They are in the group.
- The program takes the counts as they were printed. An error in a count is not luck of this kind.
- Members of one household can fall ill and die together. The program deals each death on its own.
