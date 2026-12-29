---
title: How little is enough
---

Fill a swimming pool, 50 metres long and 25 metres wide, with 2 metres of water. Now dissolve insulin in it until the water holds as much in each litre as your blood before breakfast. How much do you need? The sum gives \qty{0.73}{g}. That is less than a fifth of a cube of sugar, in a whole pool.

::: example ex:a2-08-pool (Insulin in a swimming pool)
The pool holds $V = \qty{2.5e6}{L}$. In a study of adults in Rio de Janeiro, fasting insulin lay between 15 and \qty{79}{pmol/L} in most healthy people [@schrank2024]. Take $c = \qty{50}{pmol/L}$. One mole of insulin weighs $M = \qty{5808}{g/mol}$. So the mass is
$$ m = c\,V\,M = \qty{0.73}{g}. $$
:::

The numbers with pico, a millionth of a millionth, do not say much to the eye. So count in another way.

## How many for each cell?

Share the insulin out among the cells. The fluid outside the cells, about \qty{18}{L} in the reference man, holds the hormone. A count of human cells from more than 1,500 sources gives 36 trillion for a man and 28 trillion for a woman [@hatton2023]. In words: take the moles in a litre, turn them into molecules, multiply by the litres, and divide by the cells. In symbols

$$ n = \frac{c\,N_{\text{A}}\,V}{N}. $$

::: estimate est:a2-08-per-cell (Insulin for each cell before breakfast)
For the reference man take $c = \qty{50}{pmol/L}$, the constant $N_{\text{A}} = \const{N_A}$, $V = \qty{18.4}{L}$ and $N = \qty{3.6e13}{}$. Then
$$ n = \frac{c\,N_{\text{A}}\,V}{N} = 15. $$
For the reference woman, with \qty{13.4}{L} and 28 trillion cells, the same sum gives about 14.
:::

Fifteen molecules for each cell! This is an upper guess, because the fluid in the tissues holds somewhat less insulin than the blood plasma. All the free insulin of the man weighs about 5 millionths of a gram. After a meal there is several times more, and still only some hundred molecules for each cell.

For each molecule of insulin the blood holds about 100 million molecules of glucose. @fig:a2-08-ladder puts more of the blood on one ladder.

::: figure fig:a2-08-ladder {fig=a2-08-ladder width=1 alt="A horizontal scale of concentration in steps of ten, from 10 picomoles per litre on the left to 10 millimoles per litre on the right. Marks from left to right: insulin before breakfast at 50 picomoles, adrenaline at rest at 270 picomoles, cortisol at midnight at 55 nanomoles, cortisol in the morning at 430 nanomoles, glucose at 4.8 millimoles. A line below runs from insulin to glucose with the words 100 million times."}
Some substances in the blood on a scale in which each step is ten times the last. Between insulin and glucose lie eight steps, or 100 million times. The values are those in the text.
:::

## Why so few can do so much

Four facts from this book together give the answer.

1. *The receptor holds on tightly.* Half of the insulin receptors of a rat liver cell are filled at about \qty{7}{nmol/L} [@frank1981]. For most substances in the blood that is nothing. The receptor picks insulin out of a crowd in which each molecule of insulin stands among 100 million of glucose.
2. *The cell makes the signal larger.* One filled receptor switches on many molecules inside, and each of them many more. This is [[signal-amplification]], and Volume C1 has the count for adrenaline.
3. *A part of the receptors is enough.* You find the evidence below.
4. *The hormone does no work itself.* Insulin carries no sugar. It turns on carriers that are there. A hand that opens the gate of a dam need not weigh as much as the water.

The third fact comes from liver cells of rats in a dish. Their full answer to insulin was there when about 35 percent of the receptors were filled. Half of the answer needed \qty{0.52}{nmol/L}, and half of the binding needed \qty{6.9}{nmol/L} [@frank1981]. @ex:a2-08-spare works out how many receptors were filled at half of the answer.

::: example ex:a2-08-spare (Seven in a hundred)
When a substance binds to one kind of site, the filled share is $s = c/(c + K_\mathrm{d})$, where $K_\mathrm{d}$ is the concentration at which half are filled. Volume F5 derives this rule. With $c = \qty{0.52}{nmol/L}$ and $K_\mathrm{d} = \qty{6.9}{nmol/L}$
$$ s = \frac{c}{c + K_\mathrm{d}} = 0.070. $$
:::

Seven receptors of a hundred, and the cell gives half of its answer. The others are called *spare receptors*. The name misleads, for they do not lie in a store. With more receptors on the cell, a given number is filled at a lower concentration. So the many make the cell sensitive to little.

## A message must also end

The faster a hormone is removed, the sooner the blood is ready for the next message. The liver, the kidneys and the cells that bind it take insulin away. Its half-life in healthy people is about 8 minutes, and that of glucagon about 5 [@dreyer1986; @alford1976].

::: example ex:a2-08-half-hour (Insulin after half an hour)
Let a beta cell stop. With the half-life $t_{1/2} = \qty{8.2}{min}$, after $t = \qty{30}{min}$ the share that is left is
$$ s = 2^{-t/t_{1/2}} = 0.079. $$
:::

Eight in a hundred are left after half an hour. @cmp:a2-08-half-lives gives the other hormones of this chapter. The order of the half-lives is also the order of the tasks: minutes for a fright and a meal, hours for a day, a week for the pace of the whole body.

::: compare cmp:a2-08-half-lives (Half-lives in the blood of people)
| | Half-life | Left after one hour |
| --- | --- | --- |
| adrenaline | less than 5 minutes | hardly anything |
| glucagon | about 5 minutes | hardly anything |
| insulin | about 8 minutes | less than 1 in 100 |
| TSH | about 1 hour | half |
| cortisol | 90 to 130 minutes | about two thirds |
| T3 | about 1 day | nearly all |
| T4 | about 1 week | nearly all |
:::

What if the removal fails? The receptor for insulin is also part of the way out, because the cell takes the hormone in with it. In three siblings in whom the receptor was changed, insulin had a half-life of 33.5 minutes [@dreyer1986].

## How do you count what you cannot see?

For decades people could speak of insulin in the blood and hardly measure it. A chemist who weighs sugar cannot weigh a hundred-millionth part beside it. The way out came from antibodies, the proteins with which the body holds on to foreign substances.

::: evidence ev:a2-08-antibody-count (Do people with diabetes always lack insulin?)
*Question.* Around 1950 many thought that each person with diabetes had too little insulin. Is that so in people who get diabetes as adults?

*Method.* Rosalyn Yalow and Solomon Berson took antibodies against insulin from guinea pigs. They mixed a little antibody with radioactive insulin, and added plasma of a person. The insulin of the person takes the place of the radioactive one on the antibody. The more there is, the more radioactivity stays free [@yalow1960].

*Control.* Known amounts of insulin gave a curve to compare with. People without diabetes drank the same sugar.

*Result.* Before the sugar both groups had about the same insulin: 21 units on average without diabetes and 27 with. Half an hour after \qty{100}{g} of glucose it was 143 without and 97 with. After two hours the picture had turned: 106 without, and 243 with.

*Rules out.* That there is no insulin in this form of diabetes. There was plenty, though late, and the sugar stayed high all the same. This suggests that the cells answer weakly.

*Open.* The antibody finds the shape of insulin and not its action. And a value at one time only would have told the wrong story.
:::

The unit in this result is a millionth of a unit of insulin in one millilitre, as the authors wrote it. The method is called *radioimmunoassay*, and with it one hormone after another became countable. Yalow received a Nobel Prize for it in 1977. Berson had died in 1972.

Now you can answer the bold question of the first page. The blood brings the few drops to each cell. The receptors there bind at a trace, and each of them starts a chain that grows. And the machines that move the sugar are in the cells already. Leonard Thompson's cells were ready. The message was missing.

::: check chk:a2-08-after-the-meal
After a meal insulin rises from 50 to \qty{400}{pmol/L}. How many molecules are there for each cell of the reference man? Do not start the sum from the beginning.
:::

::: check chk:a2-08-half-the-receptors
A liver cell loses half of its insulin receptors. Its highest possible answer stays nearly the same. What does change? Use the word *spare*.
:::

::: check chk:a2-08-shape-or-action
A changed insulin fits the antibody of Yalow and Berson and does not fit the receptor. What does the test show, and what does the person feel?
:::
