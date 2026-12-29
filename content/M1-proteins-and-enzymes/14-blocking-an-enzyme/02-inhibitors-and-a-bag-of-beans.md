---
title: Inhibitors and a bag of beans
---

Put ten white beans and ten red ones of the same size into a cloth bag. Close your eyes, take one bean out, look at it, put it back and shake. In half of your draws the bean is red. Now add twenty black beans and draw again. Red comes in one draw out of four. You have not taken a single red bean away.

This bag is a model of an enzyme with a competitive inhibitor. It gives the same numbers as the equation that biochemists use, and this section shows why.

## Three states and their odds

Watch one enzyme molecule for a long time and note its state every second. Without an inhibitor the site is empty, or it holds substrate. With a competitive inhibitor there is a third state: the site holds the inhibitor. There is no fourth one, because the two exclude each other.

The rate is proportional to the share of the time in which the site holds substrate. So we need the odds of the three states.

Chapter 11, Measuring speed, gives the first pair. When the substrate is as concentrated as the [[michaelis-constant|Michaelis constant]] $K_\mathrm{M}$, the site is full as often as it is empty. At twice that concentration it is full twice as often. In words: *substrate-bound to empty is as $[\text{S}]$ to $K_\mathrm{M}$*.

The second pair has the same form. The inhibitor binds and falls off, and its hold has a [[dissociation-constant|dissociation constant]]. For an inhibitor this constant has a name of its own.

::: definition def:m1-14-inhibition-constant (Inhibition constant) {lean="none: a name of a measured constant"}
The **inhibition constant** $K_\mathrm{i}$ is the dissociation constant of the complex of an enzyme with its inhibitor. At a concentration of free inhibitor equal to $K_\mathrm{i}$, and with no substrate, half of the enzyme molecules hold an inhibitor. A small $K_\mathrm{i}$ means a tight hold.
:::

So *inhibitor-bound to empty is as $[\text{I}]$ to $K_\mathrm{i}$*. Now give the empty state as many beans as $K_\mathrm{M}$ in micromoles per litre. Then the other two follow:

| State of the site | Bean | Number of beans |
| --- | --- | --- |
| empty | white | $K_\mathrm{M}$ |
| holds substrate | red | $[\text{S}]$ |
| holds the inhibitor | black | $K_\mathrm{M}\,[\text{I}]/K_\mathrm{i}$ |

One draw from the bag is one look at the enzyme. The share of red beans is the share of the greatest rate.

## The equation

The share of red is red divided by all.

::: derivation der:m1-14-competitive-rate (The rate with a competitive inhibitor) {lean="none: algebra with the three states of a chemical picture"}
The rate $v$ is the greatest rate $V_\mathrm{max}$ times the share of the enzyme that holds substrate, $[\text{S}]/(K_\mathrm{M} + [\text{S}] + K_\mathrm{M}\,[\text{I}]/K_\mathrm{i})$. Two terms of the lower line have the factor $K_\mathrm{M}$. Put them together:

$$v = V_\mathrm{max}\,\frac{[\text{S}]}{K_\mathrm{M}\left(1 + [\text{I}]/K_\mathrm{i}\right) + [\text{S}]}$$ {#eq:m1-14-competitive}

This is the [[michaelis-menten-equation|Michaelis-Menten equation]] with one change. In the place of $K_\mathrm{M}$ stands a larger number, $K_\mathrm{M}(1 + [\text{I}]/K_\mathrm{i})$. The greatest rate has not changed.
:::

Say it in words. A competitive inhibitor makes the enzyme look as if it had a larger Michaelis constant. More substrate is needed for the same rate, by the factor $1 + [\text{I}]/K_\mathrm{i}$. The equation assumes that the inhibitor falls on and off many times during the measurement, and that so little of it is bound that the free concentration is as good as the added one.

::: example ex:m1-14-malonate-rate (How much does malonate slow the enzyme?)
Take the two constants of the last section, \qty{355}{μmol/L} for succinate and \qty{14.8}{μmol/L} for malonate. Use the first in the place of $K_\mathrm{M}$. Both acids are present at \qty{1000}{μmol/L}.

*Without malonate.* The share of the greatest rate is $1000/(355 + 1000) \approx 0.738$.

*With malonate.* The factor is $1 + 1000/14.8 \approx 68.6$, so the apparent constant is $355 \times 68.6 \approx 24{,}300$ micromoles per litre. The share is $1000/(24300 + 1000) \approx 0.0395$.

About 5 % of the former rate is left. To have the full 0.738 back you would need 68.6 times more succinate, about \qty{69}{mmol/L}.
:::

The last line answers the first question of the opening. More substrate does bring the speed back. Here a hundred times more is enough.

@fig:m1-14-bean-bags shows the beans and the curves.

::: figure fig:m1-14-bean-bags {fig=m1-14-bean-bags width=1 alt="Panel a: two bags of beans. The upper one holds 10 white and 10 red beans, the lower one the same and 20 black beans. Panel b: the rate against the amount of substrate. The blue curve with no blocker passes one half at 1 Michaelis constant, the orange dashed curve with a blocker at 3. Both rise towards the same top."}
One model in two forms. (a) A white bean is an empty site, a red one a site with substrate, a black one a site with the blocker. (b) The same case as curves of @eq:m1-14-competitive, with a blocker at twice its inhibition constant.
:::

In the bag $[\text{I}]$ is $2\,K_\mathrm{i}$, so the factor is 3. With 10 red beans the share is 10 of 40, one quarter. To bring it back to one half you need 30 red beans, three times 10, as the curve says.

## Try it

::: lab lab:m1-14-bag-of-beans (A bag that behaves like an enzyme) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 people=none control="the same bag with no black beans, and a bag in which no colour can be felt"}
*Question.* Can a blocker that takes places be overcome by more substrate, and can one that does not take places?

*Your prediction.* The bag has 10 white, 10 red and 20 black beans. You add 20 more red ones. What share of 40 draws will be red? Write a number.

::: safety
Dry beans are small parts: keep them away from small children and from noses and ears. Raw kidney beans make people ill, so nothing from this lab is eaten.
:::

*You need.* An opaque cloth bag, 10 white, 30 red and 20 black beans or buttons of the same size and feel, a coin, paper and a pencil.

*Steps.*

1. *The control.* Put 10 white and 10 red beans into the bag. Shake, draw one with closed eyes, make a mark for its colour, and *put it back*. Make 40 draws. That is one round. Make five rounds.
2. *The blocker comes.* Add 20 black beans. Make five rounds of 40.
3. *More substrate.* Add 20 red beans, so that there are 30. Make five rounds of 40.
4. *Another kind of blocker.* Go back to 10 white and 10 red. When a red bean comes, toss the coin. Count the red only if the coin shows heads. Make five rounds.
5. *More substrate again.* Add 20 red beans and repeat step 4.

*Your table.* One line for each round: which bag, how many draws of 40 count as red. Then the mean and the range for each bag.

*From the table to an answer.* The model expects 20, 10 and 20 of 40 in steps 1 to 3. In step 4 it expects 10, and in step 5 the share is one half of 30 out of 40, so 15. More substrate brings the bag back in step 3. In step 5 it lifts the count too, but never above 20 of 40, however many red beans you add.

*What could be wrong.* Feel is the great source of error: if the black beans are larger, your fingers choose. Test it with a bag of 10 red and 10 black. Forgetting to put a bean back changes the bag. And 40 draws are few. Chance moves the count of one round by three or so in either direction, so judge by the mean of five rounds.

*Cleaning up.* Put the beans into a jar with the label "not for eating".

*Next.* Find the numbers of beans for an enzyme with $[\text{S}] = 2\,K_\mathrm{M}$ and $[\text{I}] = 3\,K_\mathrm{i}$, and test your answer.
:::

Nobody has yet tried this lab with our list of things. To show what chance does, a computer made the draws of steps 1 to 3. The means of five rounds were 21.0, 10.8 and 20.4.

## A number that depends on the experiment

Papers often give another number, the concentration of an inhibitor that halves the rate. It is easy to measure. But for a competitive inhibitor it depends on the substrate in the tube. The rate is halved when the lower line of @eq:m1-14-competitive has doubled, so when $[\text{I}] = K_\mathrm{i}(1 + [\text{S}]/K_\mathrm{M})$.

With little substrate this is close to $K_\mathrm{i}$. With substrate at $9\,K_\mathrm{M}$ it is ten times $K_\mathrm{i}$. Two laboratories can study one molecule and one enzyme, differ by ten times in this number, and both be right. So ask for $K_\mathrm{i}$, or for the concentration of the substrate.
