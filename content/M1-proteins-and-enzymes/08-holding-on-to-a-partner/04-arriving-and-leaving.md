---
title: Arriving and leaving
---

Crack an egg and look at the clear part. It holds a protein called avidin, and avidin holds biotin, a vitamin. Fill its four pockets, wash away the rest and come back after a month. Most of the biotin still sits in its pocket. From the rate that Michael Green measured, half of it is there after about 90 days [@delgadillo2019].

An oxygen in myoglobin stays for about a twentieth of a second. The dissociation constant told you *how full* a protein is at rest. This section adds a clock.

## Two rates that meet

A ligand can arrive only when it runs into an empty pocket. Twice as many free ligands do so twice as often, and so do twice as many empty pockets. So the rate of arriving is a [[rate-constant]] times both concentrations: $k_\mathrm{on}[\mathrm{P}][\mathrm{L}]$.

Leaving is another matter. It does not depend on the ligands outside. Each complex falls apart with the same chance in each second. So the rate of leaving is $k_\mathrm{off}[\mathrm{PL}]$. @fig:m1-08-on-off shows how the two rates meet.

::: mechanism mech:m1-08-on-off (From mixing to balance, and to letting go)
1. You mix protein and ligand. All pockets are empty, so ligands arrive fast, and hardly any leave.
2. The pockets fill. There are fewer empty ones, so fewer arrive in a second. There are more full ones, so more leave.
3. The two rates are the same. Ligands still come and go, but the number of full pockets stays. This is balance.
4. You wash the free ligand away. Now none arrives. Those in the pockets leave one after another, and half are gone after each half-life.

::: figure fig:m1-08-on-off {fig=m1-08-on-off width=1 alt="Four panels, each with six proteins with a notch, ligands as dots, and arrows for the two rates. Panel a: all notches are empty, and the arrow for arriving is long. Panel b: two are full, and both arrows are of middle length. Panel c: four are full, and the arrows are equal. Panel d: no free dots, two are full, and there is only an arrow for leaving."}
Four moments of the same six proteins. The arrows stand for the rates. (a) After mixing. (b) Filling. (c) Balance. (d) After the free ligand is washed away. This is a drawing and not to scale.
:::
:::

At balance $k_\mathrm{on}[\mathrm{P}][\mathrm{L}]$ equals $k_\mathrm{off}[\mathrm{PL}]$. Move the concentrations to one side, and you have the definition of the last section:

$$ K_\mathrm{d} = \frac{[\mathrm{P}][\mathrm{L}]}{[\mathrm{PL}]} = \frac{k_\mathrm{off}}{k_\mathrm{on}}. $$

So the number that you read from a curve at rest is also a ratio of two rates. The [[half-life]] of the complex comes from the second rate by itself, as for each first-order step: $t_{1/2} = 0.693/k_\mathrm{off}$.

::: example ex:m1-08-how-long-oxygen-stays (How long does an oxygen stay?)
For sperm whale myoglobin at \qty{20}{°C} and pH 7.0, oxygen arrives with $k_\mathrm{on}$ of about $16$ for each second and each micromole in a litre [@boechi2013]. The dissociation constant is about \qty{0.9}{µmol/L} [@birukou2010].

*Leaving.* $k_\mathrm{off}$ is $k_\mathrm{on}$ times $K_\mathrm{d}$: $16 \times 0.9 = 14.4$ for each second.

*Half-life.* $0.693/14.4 = 0.048$ seconds. Half of the oxygens have left after a twentieth of a second.
:::

## Do the two ways agree?

You can read $K_\mathrm{d}$ from a binding curve, or you can measure the two rates, each in its own experiment, and divide. If the picture of arriving and leaving is right, both roads give the same number.

::: evidence ev:m1-08-two-roads (One constant by two roads)
*Question.* Is the dissociation constant from a curve at balance the same as the ratio of the two measured rates?

*Method.* Inga Jarmoskaite and co-workers used Puf4, a protein of baker's yeast that holds a short piece of RNA. For the curve they mixed a trace of marked RNA with more and more protein, waited, and measured how much RNA was bound. For the rates they followed the binding over time. To see the leaving, they added a flood of unmarked RNA, so that any marked piece that left was not caught again [@jarmoskaite2020].

*Control.* They repeated the curve after different waiting times, until a longer wait changed nothing.

*Result.* At \qty{25}{°C} the curve gave 120 ± 30 picomoles in a litre and the rates 130 ± 30. At \qty{0}{°C} the curve gave 1.39 ± 0.09 and the rates 1.02 ± 0.08.

*Rules out.* That the curve shows something else than a balance of arriving and leaving. The two roads agree within the error at the higher temperature, and to about a third at the lower one.

*Open.* The gap at \qty{0}{°C} is larger than the stated errors. Such errors do not count a fault that sits in all repeats, such as a wrong concentration.
:::

The controls of this experiment teach a rule that is often broken. At low concentration a tight pair needs a long time to come to balance. The slowest case is little ligand. Then the time is set by $k_\mathrm{off}$ by itself, and about five half-lives bring you to 97 percent of the way.

::: example ex:m1-08-how-long-to-wait (How long must you wait?)
*At* \qty{25}{°C}, Puf4 loses its RNA at a rate of \qty{0.014}{s^{-1}} [@jarmoskaite2020]. The half-life is $0.693/0.014 = 49.5$ seconds. Five of them are $5 \times 49.5 = 247.5$ seconds, about four minutes.

*At* \qty{0}{°C} the rate is \qty{2.92e-5}{s^{-1}}. The half-life is $0.693/0.0000292 = 23733$ seconds, or 6.6 hours. Five of them are 33 hours.

*What follows.* On ice, after half an hour, the protein looks much weaker than it is. When the authors tried it, the error was sevenfold.
:::

## Tight mostly means slow to leave

Two proteins hold the same ligand, and one holds it a thousand times more tightly. The ratio $k_\mathrm{off}/k_\mathrm{on}$ is a thousand times smaller. Which of the two rates has changed?

The rate of arriving has a ceiling. Molecules must first meet, and they meet by [[diffusion>]], jostled through the water. No pocket can catch a ligand that has not arrived. The rate of leaving has no such limit. It can fall and fall, as more contacts have to open at the same time.

Antibodies show it well. An *antibody* is a protein of the blood that holds one kind of foreign molecule, and Volume S22 tells what the body does with it. Patrick England and co-workers changed single amino acids in an antibody that holds lysozyme, the enzyme of egg white. The rate of arriving stayed nearly the same in all of them. The rate of leaving varied more than a thousandfold [@england1997].

Eric Boder and co-workers went further in the other direction. They changed a piece of an antibody by chance, picked the tightest holders, and repeated this. The constant for its ligand, a green dye, fell from about \qty{0.3}{nmol/L} to \qty{0.27}{pmol/L}, a thousand times lower. The best piece let go with a half-life of five days [@boder2000]. So your second prediction has its answer: in these cases the tighter one lets go more slowly.

This is no law of nature. Arriving can be slow too, for instance when a pocket must first open. If you need to know how long a ligand stays, measure the time.

::: check chk:m1-08-same-constant
Two pairs have the same dissociation constant. In pair A both rates are a hundred times as fast as in pair B. What is the same and what is different when you mix them, and when you wash the ligand away?
:::

::: check chk:m1-08-rate-from-ratio
A complex has a $K_\mathrm{d}$ of \qty{10}{nmol/L}, and $k_\mathrm{on}$ is \qty{1e6}{L/(mol.s)}. How long is its half-life? How long would you wait before you measure a binding curve?
:::
