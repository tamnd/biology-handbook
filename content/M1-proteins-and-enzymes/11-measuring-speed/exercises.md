---
title: Exercises
---

The law is @eq:m1-11-rate-law. For the first rates of 1913 use 55 degrees for one mole of sucrose in a litre.

::: exercise exr:m1-11-first-rates {level=1 kind=data}
In the first run of 1913 the flask held \qty{333}{mmol/L} of sucrose. The reading would fall by 18.57 degrees if all of it were cut [@michaelis1913].

| Time in minutes | 0 | 7 | 26 | 117 |
| --- | --- | --- | --- | --- |
| Fall in degrees | 0 | 0.305 | 0.980 | 3.968 |

1. Calculate the mean rate from the start to each of the three later times.
2. What percent of the sugar was cut at each time?
3. The paper gives a first rate of 0.0364. Which of your three is nearest, and why is the first one not the best?
:::

::: exercise exr:m1-11-shares {level=1 kind=computation}
A made-up enzyme has a $V_\mathrm{max}$ of \qty{90}{µmol/L} in a second and a $K_\mathrm{M}$ of \qty{40}{µmol/L}. Calculate the first rate at 4, 40, 120 and \qty{360}{µmol/L} of substrate.
:::

::: exercise exr:m1-11-two-curves {level=1 kind=context}
Two curves bend over. One shows product against time, the other the first rate against substrate. Say for each why it bends, and what you would add to the flask to make the first one rise again.
:::

::: exercise exr:m1-11-which-constant {level=1 kind=context}
Say for each change what happens to $V_\mathrm{max}$, to $K_\mathrm{M}$ and to $k_\mathrm{cat}$: up, down, the same, or not to be told.

1. You use a third of the enzyme.
2. You double the substrate.
3. One side chain is changed, and only the reaction step $k_2$ becomes ten times slower. In this enzyme $k_2$ was already far smaller than $k_{-1}$.
4. You give the enzyme another substrate.
:::

::: exercise exr:m1-11-rounds {level=1 kind=computation}
A solution holds \qty{5}{mg} of a made-up enzyme in a litre. The enzyme has a molar mass of \qty{50000}{g/mol} and one active site. With plenty of substrate it makes \qty{40}{µmol/L} of product in a second. Find the concentration of active sites, the turnover number and the time for one round.
:::

::: exercise exr:m1-11-experiment-one {level=2 kind=data}
Three flasks of the first experiment of 1913 [@michaelis1913]:

| Sucrose in mmol/L | 5.2 | 20.8 | 333 |
| --- | --- | --- | --- |
| First rate in degrees per minute | 0.00866 | 0.02114 | 0.03636 |

A direct fit to all seven flasks of this experiment gives $V_\mathrm{max}$ = 0.0391 and $K_\mathrm{M}$ = \qty{17.9}{mmol/L}.

1. Calculate the rate of the law for each of the three flasks.
2. How far off is each measured rate, in percent?
3. By how much would the rate rise if you went from 333 to \qty{3330}{mmol/L}, according to the law? Why would you not try it?
:::

::: exercise exr:m1-11-sensor {level=2 kind=context}
Take glucokinase with a $K_\mathrm{M}$ of \qty{8}{mmol/L}, and a made-up form with a $K_\mathrm{M}$ of \qty{4}{mmol/L} and the same top speed.

1. Which share of the top speed does each reach at \qty{5}{mmol/L} of glucose?
2. A cell of the pancreas releases insulin when its glucokinase passes a certain speed. At which glucose does the new form reach the speed that the normal one has at 5?
3. Predict what this does to the sugar in the blood.
:::

::: exercise exr:m1-11-competing {level=2 kind=computation}
A made-up enzyme takes two substrates. For A, $k_\mathrm{cat}$ is 100 per second and $K_\mathrm{M}$ is \qty{1}{mmol/L}. For B they are 10 per second and \qty{0.01}{mmol/L}.

1. Calculate both efficiencies.
2. In a flask of its own, each substrate is at \qty{100}{mmol/L}. Which one is used faster?
3. Both are in one flask at the same concentration. Then the ratio of the two rates is the ratio of the efficiencies. Which one is used faster now, and by what factor?
4. How can the answers to 2 and 3 differ?
:::

::: exercise exr:m1-11-plan-a-table {level=2 kind=context}
You are to measure $K_\mathrm{M}$ of an enzyme. An old paper says "about \qty{0.5}{mmol/L}". You have enough enzyme for 24 flasks.

1. Choose the concentrations of substrate and the number of flasks for each.
2. How do you find out how long you may measure?
3. Name two controls, and say what each one rules out.
4. In which order do you run the flasks?
:::

::: exercise exr:m1-11-empty-pool {level=2 kind=estimation}
A bacterium has a volume of about \qty{1}{µm^3}, which is $10^{-15}$ litres. A middling substrate stands at \qty{0.1}{mmol/L}, and a middling enzyme has a turnover number of 10 per second. Say that the cell holds 1,000 molecules of this enzyme, all of them busy.

1. How many molecules of the substrate are in the cell?
2. In how many seconds would they be gone if no new ones were made?
3. What does this tell you about the substances in a cell?
:::

::: exercise exr:m1-11-rubisco-swap {level=2 kind=context}
"The rubisco of a certain cyanobacterium makes 14 rounds in a second, that of spinach only 3. Put the fast one into spinach, and the plant will grow more than four times as fast." Judge this claim.

1. Use $K_\mathrm{M}$ = 12 and \qty{170}{µmol/L} of carbon dioxide and leave out oxygen. At which concentration of carbon dioxide do the two enzymes run equally fast?
2. In a leaf cell there are less than ten. What follows?
3. What else would you have to give the plant?
:::

::: exercise exr:m1-11-product-grips {level=3 kind=data}
When a product sits in the place of the substrate, the first rate is $v = V_\mathrm{max}[\text{S}]/(K_\mathrm{M}(1 + P/K_\mathrm{P}) + [\text{S}])$. Here $P$ is the concentration of the product and $K_\mathrm{P}$ its dissociation constant.

In the flasks of @ev:m1-11-products-in-the-way sucrose and the added sugar were both at \qty{83.3}{mmol/L}, and $K_\mathrm{M}$ is 16.7. The first rate without added sugar was 1.18 times that with glucose and 1.26 times that with fructose [@michaelis1913].

1. Find $K_\mathrm{P}$ for glucose and for fructose.
2. Which of the two does the enzyme hold more tightly?
3. From more tests the paper gives 89 and \qty{58}{mmol/L}. Your values differ. How large a change in the ratio 1.18 would bring you to 89?
:::

::: exercise exr:m1-11-whole-course {level=3 kind=derivation}
The law holds at each moment of a run, as long as the products do not disturb. Then the substrate $s$ falls at the rate $V_\mathrm{max}s/(K_\mathrm{M} + s)$.

1. Show that the time in which the substrate falls from $s_0$ to $s$ is $t = \left(s_0 - s + K_\mathrm{M}\ln(s_0/s)\right)/V_\mathrm{max}$.
2. The made-up enzyme of @fig:m1-11-flat-complex has $V_\mathrm{max}$ = \qty{5}{µmol/L} in a second and $K_\mathrm{M}$ = \qty{20}{µmol/L}. How long does it take to use half of \qty{100}{µmol/L}? How long for the next quarter?
3. What does the formula become when $s_0$ is far above $K_\mathrm{M}$, and what when it is far below?
:::

::: exercise exr:m1-11-tied-constants {level=3 kind=derivation}
Now let the last step also run backwards, with the rate constant $k_{-2}$: enzyme and product make the complex.

1. At equilibrium each step runs as fast forwards as backwards. Write this for both steps.
2. Show that the equilibrium constant $[\text{P}]/[\text{S}]$ is $k_1 k_2/(k_{-1}k_{-2})$.
3. A mutation makes $k_2$ ten times smaller. What must happen to the other three constants together? Which rule of Chapter 10, How enzymes speed up reactions, is this?
:::

::: exercise exr:m1-11-water-test {level=3 kind=context}
A paper says that a made-up enzyme is "limited by diffusion", because its efficiency is $2 \times 10^{8}$ litres per mole in a second.

1. Why is the number not enough?
2. Plan the test with thicker water. Say what you would measure, at which substrate concentrations, and with which two controls.
3. Draw the result that you expect if the paper is right, and the result if it is wrong.
4. The efficiency falls to 0.7 when the solution is twice as thick. What do you conclude?
:::
