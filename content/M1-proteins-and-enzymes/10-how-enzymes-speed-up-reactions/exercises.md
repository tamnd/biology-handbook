---
title: Exercises
---

Use \qty{5.7}{kJ/mol} for one factor of ten at \qty{25}{°C}, and $R = \const{R}$.

::: exercise exr:m1-10-name-the-parts {level=1 kind=context}
Name the substrate, one product and the enzyme in each sentence.

1. Lactase from the wall of the gut cuts the sugar of milk into glucose and galactose.
2. In a cut potato, catalase makes water and oxygen from hydrogen peroxide.
3. Hexokinase puts a phosphate from ATP on glucose. (Here there are two substrates.)
:::

::: exercise exr:m1-10-own-weight {level=1 kind=computation}
A made-up enzyme has a molar mass of \qty{50000}{g/mol} and one active site. Its substrate has \qty{250}{g/mol}. The enzyme breaks down its own weight of substrate in 4 seconds. How many rounds does one active site make in a second?
:::

::: exercise exr:m1-10-peptide-factor {level=1 kind=computation}
A peptide bond in water has a half-life of about 600 years at \qty{25}{°C}. In the active site of a made-up enzyme it is 0.06 seconds. How large is the rate enhancement? A year has $3.156 \times 10^{7}$ seconds.
:::

::: exercise exr:m1-10-lock-pictures {level=1 kind=context}
Say for each observation whether a stiff lock explains it, or whether you need induced fit.

1. An enzyme cuts the α form of a sugar and not the β form.
2. A molecule smaller than the substrate gets into the pocket, and no reaction follows.
3. A sugar that cannot react makes the enzyme split ATP faster.
:::

::: exercise exr:m1-10-krebs-table {level=2 kind=data}
Here are all samples of Krebs with fresh enzyme and a printed time [@krebs1953].

| Trial | Time in hours | Malate to fumarate |
| --- | --- | --- |
| 1 | 2 | 4.34 |
| 1 | 4 | 4.41 |
| 1 | 5 | 4.37 |
| 1 | 7 | 4.52 |
| 2 | 2.5 | 4.42 |
| 2 | 5 | 4.43 |
| 2 | 24 | 4.52 |

1. Calculate the mean and the range.
2. Does the ratio still rise between 2 and 24 hours? What speaks for it, and what against it?
3. What percent of the whole is malate at the lowest and at the highest ratio?
:::

::: exercise exr:m1-10-free-energy-of-malate {level=2 kind=computation}
The standard free energy change is $\Delta G^\circ = -RT \ln K$ (Volume F2, Chapter 13).

1. Calculate it for fumarate to malate with $K = 4.42$ at \qty{298}{K}.
2. What is it with twice as much fumarase?
3. The hill in water is lower by \qty{80}{kJ/mol} with a made-up enzyme. What does that change in your answer to 1, and what does it change in the time?
:::

::: exercise exr:m1-10-two-constants {level=2 kind=computation}
A made-up reaction from A to B has a forward constant of \qty{0.30}{1/min} and a constant for the way back of \qty{0.10}{1/min}, with a certain amount of enzyme.

1. What is $K$, and what percent is B at rest?
2. How long does half of the way to rest take?
3. The enzyme is replaced by one that is 20 times as active. Answer 1 and 2 again.
:::

::: exercise exr:m1-10-three-grips {level=2 kind=computation}
Three made-up enzymes work on the same substrate. The table shows by how much each lowers the bound substrate and the transition state, in kJ/mol. In water the hill is 85 high.

| Enzyme | Bound substrate | Transition state |
| --- | --- | --- |
| P | 40 | 45 |
| Q | 5 | 40 |
| R | 20 | 77 |

1. How high is the climb for each once the substrate is bound?
2. Put them in order of speed, and give the rate enhancement of the fastest as a power of ten.
3. Which one holds the substrate best? What does that tell you?
:::

::: exercise exr:m1-10-foam-table {level=2 kind=data}
A class did the potato test. The numbers are made up, in millimetres of foam after two minutes.

| Cup | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| no potato | 0 | 0 | 1 | 0 | 0 |
| cooked, one spoon | 1 | 0 | 2 | 1 | 1 |
| raw, one spoon | 17 | 20 | 16 | 19 | 18 |
| raw, two spoons | 26 | 29 | 24 | 30 | 26 |

1. Calculate the four means.
2. What do the ranges tell you about heat?
3. By what factor does the second spoon raise the foam? Give two reasons why it is not 2.
:::

::: exercise exr:m1-10-breath {level=2 kind=estimation}
In water, bicarbonate gives off carbon dioxide with a half-life of about 27 seconds. Blood passes a lung bubble in about one second.

1. Estimate which share of the bicarbonate would react in that second without an enzyme.
2. How short must the half-life be so that 99 percent reacts in one second?
3. By what factor must an enzyme speed up the reaction at least?
:::

::: exercise exr:m1-10-both-sides {level=3 kind=context}
Krebs started only from fumarate. Plan the missing test: does the mixture come to the same ratio from the malate side?

1. What goes into each tube, and which tubes do you need as controls?
2. When do you take samples, and how do you know that a mixture is at rest?
3. Which result would force you to give up the principle that an enzyme keeps the ends? Name one simpler explanation that you would check first.
:::

::: exercise exr:m1-10-hot-tube {level=3 kind=computation}
In a made-up experiment a reaction has a half-life of 10 hours at \qty{200}{°C}. Its activation energy is \qty{160}{kJ/mol}.

1. Calculate the half-life at \qty{25}{°C} with the Arrhenius equation.
2. The activation energy could be wrong by \qty{5}{kJ/mol} in either direction. How far does your answer move?
3. What does this tell you about the number "78 million years"?
:::

::: exercise exr:m1-10-same-factor {level=3 kind=derivation}
Let a reaction have the forward barrier $E_\text{f}$ and the barrier for the way back $E_\text{b}$. An enzyme lowers the top of the hill by an amount $D$ and leaves both ends where they are.

1. Write the two barriers with the enzyme.
2. With $k = A\,e^{-E/(RT)}$ and the same $A$ as before, show that both rate constants grow by the factor $e^{D/(RT)}$.
3. Show that $K$ stays the same.
4. Now let the enzyme also hold the substrate, lower by $S$. What is the factor for the forward step from the bound substrate?
:::

::: exercise exr:m1-10-three-mutants {level=3 kind=data}
Three made-up forms of an enzyme each lack one side chain. "Hold" is the amount of substrate at which half of the enzyme is filled, so a small number means a tight hold. "Speed" is the number of rounds in a second when all of the enzyme is filled.

| Form | Hold in µmol/L | Speed |
| --- | --- | --- |
| whole | 20 | 100 |
| without side chain 1 | 200 | 100 |
| without side chain 2 | 20 | 1 |
| without side chain 3 | 2 | 1 |

1. What does each of the three side chains do? Use the picture of the hill.
2. By how many kJ/mol does side chain 2 hold the transition state?
3. Form 3 is the odd one. It holds the substrate *better* without the side chain. How can a side chain that weakens the hold be good for the enzyme?
4. Which control do you need before you believe the line for form 2?
:::

::: exercise exr:m1-10-too-much-enzyme {level=3 kind=context}
The principle says "a catalyst that is there in a small amount". A student puts in so much fumarase that there is one enzyme for every two molecules of substrate. The enzyme in this made-up case holds malate tightly and fumarate loosely. After the mixture has come to rest, the student destroys the enzyme with acid and at once measures malate and fumarate.

1. Will the measured ratio be larger or smaller than 4.42, or the same? Give the reason.
2. Does this break the principle?
3. How would you change the test to get the right $K$?
:::
