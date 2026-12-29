---
title: What an enzyme cannot change is the equilibrium
---

Your cells turn fumarate into malate. Fumarate has four carbon atoms and a double bond in the middle. Water adds to the double bond, and malate is there. With no enzyme half of the fumarate would need 700,000 years. With the enzyme fumarase it is a matter of minutes to hours in a test tube.

The reaction runs in both directions: malate can lose the water again. So the mixture comes to rest at an [[chemical-equilibrium|equilibrium]] with both of them in it. The ratio at rest is the [[equilibrium-constant|equilibrium constant]]:

$$ K = \frac{[\text{malate}]}{[\text{fumarate}]}. $$

(The water is there in such excess that its amount does not change, so it is left out.) Now you add a little protein, and the reaction runs many millions of times faster. Does the mixture also come to rest somewhere else?

## Good enzyme, tired enzyme

In 1953 Hans Krebs published a careful table on this reaction. One of his three trials went slowly, and that one answers our question.

::: evidence ev:m1-10-same-rest (Does the state of the enzyme change the point of rest?)
*Question.* When fumarase works, does the final ratio of malate to fumarate depend on how active the enzyme is?

*Method.* Hans Krebs started with fumarate, at \qty{25}{°C} and pH 7.4, and added fumarase from the heart of a sheep. From time to time he took a sample and measured malate and fumarate [@krebs1953]. In two trials the enzyme was fresh.

*Control.* In the third trial the same preparation had been stored for about six days and had lost much of its activity. All else was the same.

*Result.* With fresh enzyme the ratio was 4.34 after two hours and stayed between 4.34 and 4.52, up to 24 hours. With the stored enzyme it was 2.55 after two hours, 3.37 after four and 4.29 after six. The last sample gave 4.38. The mean of all eight values at rest was 4.42.

*Rules out.* That the enzyme sets the ratio. Then the tired enzyme would have come to rest at a lower value. It only came there later.

*Open.* All three trials started from fumarate. A stricter test also starts from malate and meets the same ratio from the other side. The table of this paper does not have it.
:::

@fig:m1-10-malate-ratio shows the numbers. If you had stopped the tired enzyme after two hours, you would have written down that a weak enzyme gives less malate. It is a common mistake. A mixture that has not come to rest yet has no equilibrium to measure.

::: figure fig:m1-10-malate-ratio {fig=m1-10-malate-ratio width=0.9 alt="The ratio of malate to fumarate against the time in hours. A dashed level line stands at 4.42. Filled circles for the fresh enzyme lie close to it from 2 to 24 hours. Open squares for the stored enzyme rise towards it: 2.55 after two hours, 3.37 after four, 4.29 after six."}
Malate and fumarate with fumarase from the heart of a sheep, at \qty{25}{°C} and pH 7.4. The stored enzyme comes later to the same line. The dashed line is the mean at rest, 4.42. Data from the table of Krebs [@krebs1953]. His last sample with the stored enzyme, 4.38, has no time printed and is not drawn.
:::

::: example ex:m1-10-read-the-ratio (How much malate is that?)
Read the ratio of the stored enzyme after two hours: 2.55 parts of malate for each part of fumarate. Malate is then $2.55/(2.55 + 1) = 0.718$ of the whole, so about 72 percent.

At rest the ratio is 4.42. Malate is $4.42/(4.42 + 1) = 0.815$ of the whole, so about 82 percent.

Krebs started with \qty{50}{mmol/L} of fumarate. At rest there are $50 \times 0.815 = 40.8$ mmol/L of malate, and $50 - 40.8 = 9.2$ mmol/L of fumarate are left. No amount of enzyme gets you the last nine.
:::

## Why it cannot be otherwise

These are data for one enzyme. There is also an argument that holds for all of them. Suppose that some enzyme did shift the point of rest. With the enzyme, the mixture holds more malate at rest, and without it, less. Then you could do this:

1. Hold the enzyme in a tea bag. Hang it in the mixture at rest. Malate forms, and heat comes out, because this reaction gives off heat.
2. Lift the bag out. Now the mixture has too much malate. In time it goes back to its old point of rest.
3. Hang the bag in again. Malate forms once more, and heat comes out once more.

Each time you could drive a small engine between the two states. It would run for ever and use up nothing. No such engine exists, for it would break the laws of energy and entropy of Volume F2, Chapter 11. So the enzyme cannot shift the point of rest.

::: principle prin:m1-10-equal-ends (An enzyme keeps the ends) {scope="any reaction and any catalyst that is there in a small amount and comes out unchanged, at constant temperature and pressure" evidence=ev:m1-10-same-rest}
An enzyme changes how fast a reaction comes to equilibrium. It does not change the equilibrium constant or the free energy change of the reaction.
:::

@fig:m1-10-equal-ends shows the same as a picture. The path with the enzyme has a lower hill, and the two ends stand where they stood. The free energy change $\Delta G$ is the difference between the two ends, and it does not know which path you took.

::: figure fig:m1-10-equal-ends {fig=m1-10-equal-ends width=0.9 alt="An energy diagram with two levels, fumarate and water at the left and malate a little lower at the right. A high thin hill joins them without the enzyme. A much lower plum path with fumarase joins the same two levels, with a small dip before and after its top. A double arrow between the levels is marked Delta G."}
One reaction with and without its enzyme. Only the hill between the ends changes. The dips on the lower path are the states in which the molecule sits in the enzyme. The heights are not to scale: the high hill is in truth many times higher than the drop.
:::

## Both ways at once

A lower hill is lower from both sides. Fumarase also turns malate back into fumarate faster, and by the same factor. At rest the two directions run equally fast. So the ratio at rest is the ratio of the two rate constants, forward over back: $K = k_\text{forward}/k_\text{back}$. If $K$ stays and one constant grows a millionfold, the other one must do the same.

::: example ex:m1-10-ten-times-more (Ten times as much enzyme)
Take made-up round numbers for a small amount of enzyme. The forward constant is \qty{0.442}{1/h} and the constant for the way back is \qty{0.100}{1/h}. Their ratio is 4.42, as it must be.

The mixture comes closer to rest with the sum of the two, $0.442 + 0.100 = 0.542$ for each hour. So half of the way to the point of rest takes $0.693/0.542 = 1.28$ hours.

Now add ten times as much enzyme. Both constants grow ten times, to 4.42 and 1.00. Half of the way takes $0.693/5.42 = 0.128$ hours, which is under eight minutes. The ratio at rest is $4.42/1.00 = 4.42$.
:::

This answers your first prediction. Ten times the enzyme gives more product *in the first minutes*, and the same amount at the end.

## How a cell gets more than its share

And yet a cell can turn nearly all of its fumarate into malate. The next enzyme in the chain uses up the malate as it forms, and the reaction runs on towards a rest that it does not reach.

A cell can also drive a reaction uphill. To put a phosphate on glucose takes free energy. By itself, with loose phosphate, the reaction would come to rest with hardly any product. Hexokinase runs a different reaction, in which ATP gives the phosphate, and the sum of the two runs downhill. That is [[energy-coupling|energy coupling]], and the free energy comes from ATP. The enzyme is the place where the two meet.

So keep two questions apart. *Can it run, and how far?* Ask the free energy. *Will it run before dinner?* Ask the enzyme.

::: check chk:m1-10-from-malate
You start with pure malate and add fumarase. What is the ratio of malate to fumarate at rest?
:::

::: check chk:m1-10-only-one-way
A label says: "Our enzyme speeds up the forward reaction and leaves the back reaction as it was." Why can this not be true?
:::

::: check chk:m1-10-stopped-too-early
In a test, enzyme A gives a ratio of 3 after an hour and enzyme B a ratio of 1. A classmate says that A has the better equilibrium. What do you ask for?
:::
