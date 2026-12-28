# hundred

The simulation of F12, Chapter 14. An advertisement says that a medicine makes an illness "one quarter less". Is this a lot? The program draws one hundred people, so that you can count.

## The model

The program follows the same 100 people two times: once without the medicine and once with it. Without it, 4 of them fall ill. With it, 3 of them fall ill. 2 of the 100 have a side effect of the medicine. All these numbers are made up, and they belong to no real medicine.

You can say the result in two ways, and both are true:

- 3 is one quarter less than 4.
- Of 100 people, 1 person stays well because of the medicine. For the other 99 the medicine changes nothing about this illness.

In real life nobody can see the same people two times. A trial takes two groups of different people. So the program also plays trials with 100, 1,000 and 10,000 people in each group. Each person without the medicine falls ill with a chance of 4 in 100, and each person with it with a chance of 3 in 100.

## Run

```sh
cd sims
go run ./F12/hundred -out F12/hundred/out
```

Flags, the numbers that you may change: `-without` (4), the ill people of 100 without the medicine; `-with` (3), the ill people with it; `-side` (2), the people with a side effect; `-trials` (2000), how many times each trial is played; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the drawing.

## Output

- `result.txt`: the drawing of the 100 people, with one mark for each person, and the result in words.
- `people.csv`: the 100 people in a table, for a figure.
- `trials.csv`: how many trials of 100 show the medicine as better, the same or worse.
- `summary.json`: the main numbers.

In the drawing 3 people fall ill with the medicine and without it, 1 stays well because of it, 2 have a side effect and are not helped, and 94 stay well in each case. So about 100 people take the medicine for each one who stays well because of it.

| People in each group | The medicine does better | The same | Worse |
| --- | --- | --- | --- |
| 100 | 59 trials of 100 | 14 | 27 |
| 1,000 | 88 | 3 | 10 |
| 10,000 | 100 | 0 | 0 |

The medicine is the same in all three rows. In a small trial it looks useless or harmful in 41 trials of 100. The numbers of a row are rounded, so they can add up to 101.

## Tests

- From 4 to 3 in 100 is a fall of exactly 1/4, and of exactly 1 person in 100. The fractions have no rounding.
- The drawing has the numbers that you asked for, with each seed.
- For groups of one person, the chances agree with a sum by hand.
- The trials that are played agree with the exact chance. With 4,000 trials the share may be off by 4 standard errors, at most 0.032. With a new seed, a correct program would fail one of the two comparisons about once in 8,000 times.

## Things to change

- Run it with `-without 40 -with 30`. The illness is again one quarter less, but now 10 people in 100 stay well because of the medicine, and not 1.
- Run it with `-with 4`. The medicine now does nothing, but it still does better in 45 of 100 small trials.
- Run it with other seeds. The people with the marks move to other places, and the numbers stay the same.

## What the model leaves out

The program says who falls ill and not how ill they are, and it does not weigh a side effect against the illness. In a real trial the chance is different for old and young people, and some people stop taking the medicine. A real report also gives a range for each number, because a trial has chance in it. The program gives no advice about any medicine. For a question about a medicine that you take, ask a doctor or a pharmacist.
