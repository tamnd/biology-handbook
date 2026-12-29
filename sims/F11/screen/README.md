# screen

The simulation of F11, Chapter 4. A screening test finds 90 of 100 affected people and clears 95 of 100 of the others. When it says "positive", how often is this true?

## The model

The people, the condition and the test are invented. Of 100,000 people 1 in 100 is affected. The test gives a positive result to 90 of 100 affected people (its sensitivity is 90 percent) and a negative result to 95 of 100 of the others (its specificity is 95 percent).

With sensitivity s, specificity c and the share p of affected people, the share of true positives among all positives is sp divided by sp + (1 - c)(1 - p). Here it is exactly 2/13. The program works out the counts with fractions. Then it draws one crowd, person by person.

With `-second`, all people with a positive result have a second test, and "positive" means positive in both tests. The second test is independent of the first. In real life two tests are often not independent: the thing that made the first one wrong can make the second one wrong too.

## Run

```sh
cd sims
go run ./F11/screen -out F11/screen/out
```

Flags, the numbers that you may change: `-people` (100000); `-affected` (1), of 100 people, how many are affected; `-sensitivity` (90); `-specificity` (95); `-second`, for the second test; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result.

## Output

- `result.txt`: the result in words and two tables.
- `counts.csv`: the four counts, as one expects them and in the run.
- `table.csv`: the share of true positives for 0.1, 1, 10 and 50 percent affected.
- `summary.json`: the main numbers.

| | Expected | In one run |
| --- | --- | --- |
| Affected, positive (true positive) | 900 | 883 |
| Not affected, positive (false positive) | 4,950 | 4,908 |
| Affected, negative (missed) | 100 | 114 |
| Not affected, negative (correct) | 94,050 | 94,095 |

So 900 of 5,850 positive results are true, about 15 of 100. In the run it was 883 of 5,791. The same test in other groups of people:

| Affected, of 100 | True, of 100 positive results |
| --- | --- |
| 0.1 | 1.8 |
| 1 | 15.4 |
| 10 | 66.7 |
| 50 | 94.7 |

The share rises when more people of the group are affected. The test is the same in each row.

## Tests

- The four expected counts are exactly 900, 4,950, 100 and 94,050, and the share is exactly 2/13.
- With a second independent test the share is exactly 36/47. This is also the share of one test in a group with 2/13 affected.
- The share rises at each step of 1/1000 in p, in fractions with no rounding, for 12 pairs of sensitivity and specificity, with one test and with two. With a specificity of 100 percent it is 1 for each p.
- A test that finds 5 of 100 affected people and alarms 5 of 100 others knows nothing, and the share stays p.
- In 20 runs with one test and 20 runs with two, each count may be off by 4 standard errors. The largest distance was 2.46. With new seeds, a correct program would fail one of the 160 comparisons about once in 100 times.

## Things to change

- Run it with `-second`. Now 77 of 100 people who are positive two times are affected. But the two tests together miss 190 affected people and not 100.
- Run it with `-affected 10`. The same test is now right in 67 of 100 positive results.
- Run it with `-specificity 99`. The false positives fall from 4,950 to 990, and 48 of 100 positive results are true.

## What the model leaves out

The sensitivity and the specificity are the same for each person. In real groups they can differ with age, sex and the stage of an illness, and they are not known exactly. The program does not say what comes after a positive result, what an alarm costs a person, or what an early answer can do for them. It cannot decide whether a test should be offered, or whether a person should say yes or no to it. For a question about a test of your own, ask a doctor or a nurse.
