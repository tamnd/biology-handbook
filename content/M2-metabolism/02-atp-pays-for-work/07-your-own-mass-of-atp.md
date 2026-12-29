---
title: Your own mass of ATP
---

Imagine that you had to carry home from a shop the ATP that your cells use in *one day*. How large a bag do you need? Take your guess from the start of the chapter, and then we count.

## A day by hand

::: estimate est:m2-02-atp-a-day (How much ATP in a day?)
*What we need.* The energy that a person turns over, the share of it that passes through ATP, and the pay for each mole.

*The energy.* An adult at rest gives off about 100 watts, as much as an old light bulb [@milo2015]. A day has 86,400 seconds, so that is $100 \times 86400 = 8.64 \times 10^{6}$ joules, or 8,640 kilojoules.

*The share.* We take 40 percent. This is an assumption. Chapter 7, The respiratory chain, counts what one glucose can give.

*The pay.* We take \qty{50}{kJ/mol}, near the values in cells of @sec:the-price-in-three-cells.

*The amount.* $8640 \times 0.40/50 = 69$ moles.

*The mass.* One mole of ATP weighs 507 grams. So $69 \times 0.507 = 35$ kilograms.
:::

Thirty-five kilograms in a day, for a person who sits. A person who digs or runs needs more.

There is not so much ATP in the body. The same molecules go round, like the coat tags of a theatre: a few hundred serve many thousands of guests in a year, because each tag comes back.

::: definition def:m2-02-atp-turnover (Turnover of ATP) {lean="none: a rate with a unit, defined in words"}
The **turnover of ATP** in a cell, a tissue or a body is the amount of ATP that is split, and made again, in a unit of time. Divided by the amount that is there, it tells how many times each molecule goes round in that time.
:::

## Why others say 65 kilograms

Look into another book and you may find 65 kilograms, about the mass of a whole adult. You met this number in Volume C1. It goes back to a short article of Peter Rich in *Nature* in 2003 [@rich2003b]. Who is right?

Rich starts from an average person at rest who turns over 420 kilojoules in an hour. That is 117 watts, more than our 100. Rich's article then has $9 \times 10^{20}$ molecules of ATP made in a second. Over a day this is 129 moles, or 65 kilograms. If each mole is worth 50 kilojoules, then 64 percent of the energy of the food must have passed through ATP. We took 40.

| What we assume | ATP in a day |
| --- | --- |
| 100 W, share 40 percent, 50 kJ/mol | 35 kg |
| 80 W instead of 100 | 28 kg |
| 60 kJ/mol instead of 50 | 29 kg |
| share 55 percent instead of 40 | 48 kg |
| Rich: 117 W, and in effect 64 percent at 50 kJ/mol | 65 kg |

So nobody made a mistake. The safe sentence is this: a resting person uses *tens of kilograms of ATP in a day, more or less their own mass*. When you meet such a number, ask for its assumptions before you ask for its digits.

::: pitfall
A larger pay for each mole makes the *mass smaller*. With 30.5 in the place of 50 the same day would need 57 kilograms.
:::

## How long does the stock last?

How much ATP is in the body at one moment? We can count the largest part, the muscles.

::: example ex:m2-02-stock (The stock in the muscles)
*Step 1. The muscle.* Ian Janssen and co-workers imaged 468 women and men. On average the men had 33 kilograms of muscle and the women 21 [@janssen2000].

*Step 2. The water in it.* We take 0.7 litres for each kilogram. For men this is $33 \times 0.7 = 23$ litres.

*Step 3. The ATP.* At \qty{8.2}{mmol/L} it is $23 \times 0.0082 = 0.19$ moles, or 96 grams. For women the same steps give 0.12 moles, or 61 grams.

*Step 4. The time.* At 69 moles in a day, or 0.80 millimoles in a second, 0.19 moles would last $0.19/0.00080 = 240$ seconds: four minutes. For women it is two and a half.
:::

Take care with the last step. It gives the stock of muscle to the use of the whole body, and a body cannot do that. ATP with its four charges hardly passes a cell membrane. So each cell has its own purse, and has to fill it where it stands.

Volume C1 works with a stock of about 50 grams. With our 35 kilograms each molecule then goes round 700 times in a day, or once in two minutes.

## Three cells, three purses

Now it is your turn to count.

::: lab lab:m2-02-atp-in-numbers (ATP in numbers) {kind=data data=atp-in-cells hazard=0 minutes=45 people=none}
*Question.* How long would the ATP in a cell last if no new ATP were made?

*Your prediction.* Put these three in order, from the shortest time to the longest, and write a guess beside each: a growing bacterium, the brain, a red blood cell.

*Work.*

1. Open `extract/content.csv` and `extract/use.csv` in the data folder. Each row has a BNID, the number of its entry in the free database BioNumbers [@milo2010]. Look up at least one of them there and read what the entry says about the method.
2. For each of the three cells write the content of ATP in millimoles per litre. For the brain take the value of a nerve cell of a rat.
3. Turn each use into millimoles per litre *in one second*. Watch the units: one row counts in minutes, one in seconds and one in hours.
4. Divide the content by the use.
5. The red cell has a lowest and a highest use. Work out both times.

*What could be wrong.* Look at the species and at the litre. Is the content for the same animal as the use? Is it a litre of cell water, of whole cells or of tissue? Which of your three times would change most if you put it right?

*Next.* The folder also has a liver cell with its three concentrations. Use it to check your answer to @chk:m2-02-liver-count.
:::

Do the lab before you read on. The bacterium *Escherichia coli* on acetate holds \qty{2.6}{mmol/L} and uses 855 millimoles per litre in a minute [@lowry1971; @walsh1984]. That is 14 in a second. The stock lasts \qty{0.18}{s}, about the time that you need to blink.

The human brain uses 0.080 millimoles per litre in a second [@bernstein2003]. With the content of a nerve cell of a rat, 2.59, that makes 32 seconds. Two species are mixed here, so say "about half a minute" and no more.

The red cell uses between 1 and 2 millimoles for each litre of cells in an *hour* [@lew2017]. It holds 2.25. So its stock lasts one to two hours.

From a fifth of a second to two hours: a factor of twenty thousand or more. The content differs hardly at all. All three cells hold two to three millimoles in a litre. What differs is the traffic. The amount of ATP in a cell tells you nothing about how hard it works.

::: check chk:m2-02-rounds
A cell holds \qty{5}{mmol/L} of ATP and splits \qty{0.5}{mmol/L} in a second. How long does one round take? How many rounds does a molecule make in an hour?
:::

::: check chk:m2-02-no-common-purse
Why could the ATP of a resting leg not keep the brain going for a few minutes?
:::
