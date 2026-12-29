# flowfick

The simulation of A2, Chapter 10. How much blood does the heart move in a minute? The program finds it from the use of oxygen, and then asks how well the measurements must be made.

This is a teaching model with round numbers. It is no medical instrument: do not use it to judge the heart of a person.

## The model

Each litre of blood that passes the lungs takes up some oxygen. This is what a litre holds in the arteries, less what it held when it came back in the veins. All the oxygen that the body takes up goes this way, so

    output of the heart = oxygen taken up in a minute / oxygen taken up by a litre

Adolf Fick published this idea in 1870 (Laszlo 2004; `laszlo2004` in `refs/`). The blood of the veins must be mixed blood from near the heart. Blood from a vein of the arm will not do, because each organ takes its own share of oxygen.

The program then repeats the three measurements many times. Each time each of them has its own error by chance, from a normal distribution. The program puts the answers in order and gives the two ends of the middle 95 percent.

The standard numbers are round numbers for an adult at rest, and they belong to no person. The error of 2 percent is made up.

## Run

```sh
cd sims
go run ./A2/flowfick -out A2/flowfick/out
```

Flags: `-uptake` (250), in mL of oxygen each minute; `-arterial` (200) and `-venous` (150), in mL of oxygen for each litre of blood; `-rate` (70), the beats in a minute; `-error` (2), the error of each measurement in percent, as one standard deviation; `-repeats` (10000); `-seed` (20270101); and `-out`. With no `-out`, the program only prints its result.

## Output

- `result.txt`: the text that the program prints.
- `flow.csv`: the output of the heart for an uptake of 100 to 3,000 mL each minute, when a litre leaves 50, 100 or 150 mL behind.
- `repeats.csv`: the share of the repeated answers in each class of 0.1 litres each minute.
- `spread.csv`: the middle 95 percent of the answers for five differences between arteries and veins. The arteries hold 200 mL in a litre and the error is 2 percent, whatever the flags say.
- `summary.json`: the main numbers.

The standard run gives 250/50 = 5 litres each minute, and 71 mL for each beat. With the errors, 95 of 100 answers lie between 4.17 and 6.19 litres each minute.

| Difference, in mL for each litre | Output, in litres each minute | Middle 95 percent |
| --- | --- | --- |
| 40 | 6.25 | 4.96 to 8.43 |
| 50 | 5.00 | 4.16 to 6.26 |
| 75 | 3.33 | 2.94 to 3.83 |
| 100 | 2.50 | 2.28 to 2.76 |
| 150 | 1.67 | 1.56 to 1.78 |

The row for 50 is a second set of repeats, so its ends differ a little from those of the standard run. An error of 2 percent in each of two large numbers becomes 10 percent of their small difference. So the answer is least certain when the veins still hold much oxygen, as they do at rest.

## Tests

- Worked by hand: 250 mL in a minute, divided by 200 - 150 = 50 mL in a litre, is 5 litres in a minute.
- A body with a known flow, solved with `lib/ode`: blood flows into the tissues, the cells use oxygen, and mixed blood flows out. The rule is not in this body, and it finds the flow within 1e-9 of its value for 60 bodies from rest to hard work.
- The rule needs a steady state. One time of passage after the cells begin to use oxygen, the veins do not yet show all of it, and the rule gives 7.91 in place of 5 litres. The test compares this with 5/(1 - 1/e).
- Small errors spread by the known rule: the squares of the relative errors of the uptake and of the difference add up. With an error of 0.1 percent and 100,000 repeats, the spread agrees within 0.9 percent for each of 20 seeds. A correct program would fail for about 1 in 800 such sets of seeds.
- With no error all answers are 5. The same seed gives the same result, and another seed gives another one.

## Things to change

- Run `-uptake 2000 -venous 75 -rate 150`, a person who works hard. The output is 16 litres each minute, and each beat moves 107 mL. The error of the difference is now only 3 percent of it.
- Run `-error 1`. Now 95 of 100 answers lie between 4.55 and 5.53 litres each minute.
- Run `-seed 1` and `-seed 2`. The ends of the middle 95 percent move by a few hundredths of a litre, and the output of 5 litres stays.

## What the model leaves out

The use of oxygen and the flow are steady, and the test shows what happens when they are not. A real measurement takes minutes, and the person must stay in one state for all of it. A little blood goes past the alveoli and takes up no oxygen there. The lung also uses a little oxygen itself. The errors here are by chance, and they become smaller with more measurements. A device that always reads too high gives an error that no repeat removes.
