---
title: Beetles in a jar
---

The red flour beetle (*Tribolium castaneum*) is a small brown insect of stored flour. Its whole life fits into a jar. An egg becomes a larva that feeds, the larva becomes a pupa that lies still, and out of the pupa comes an adult. Larvae also eat eggs, and adults eat eggs and pupae. Here the crowd acts through the mouth.

In the 1990s Robert Costantino, Robert Desharnais, James Cushing, Brian Dennis and later Shandelle Henson used this for a hard test [@costantino1997; @dennis2001]. They said in advance at which setting a jar would settle, cycle or run into chaos, and then they counted.

## Three numbers and one step

A pupa and an adult do different things, so the state has three numbers: $L$ larvae that feed, $P$ pupae and other animals that no longer feed as larvae, and $A$ adults. The step is two weeks, about the time of the larva and of the pupa. @fig:f5-02-beetle-jar has the boxes.

::: figure fig:f5-02-beetle-jar {fig=f5-02-beetle-jar width=1 alt="Panel a: three rounded boxes with drawings of a larva, a pupa and an adult beetle. Solid arrows lead from larva to pupa to adult, and back as eggs. Dashed arrows with a minus sign lead from the larva and the adult to the eggs, and from the adult to the pupa. Panels b, c and d: larvae against 80 weeks. Panel b settles near 20, panel c has peaks of different heights, and panel d a peak every third step."}
(a) The life of the beetle. Solid arrows are animals that move on, dashed arrows are losses by eating. (b) to (d) Larvae in runs of the model. These dots are computed and are not counts. (b) The jar that nobody changes. (c) $c_3 = 0.35$. (d) $c_3 = 0.50$.
:::

::: model mod:f5-02-beetles (Larvae, pupae and adults) {lean="none: a set of assumptions about beetles, with fitted numbers from its source"}
*Assumptions.* All animals of a stage are alike. Each further eater multiplies the chance of an egg or a pupa to survive by the same factor. Food, warmth and space stay the same.

*The rule.*
$$ L_{t+1} = b A_t\, e^{-c_1 L_t - c_2 A_t}, $$
$$ P_{t+1} = (1 - d_1)\, L_t, $$
$$ A_{t+1} = P_t\, e^{-c_3 A_t} + (1 - d_2)\, A_t. $$

*Where it fails.* Some stages fall to a few animals. The rule gives a mean, and luck decides around it.
:::

Each adult gives $b$ larvae in one step, less those eaten as eggs. The exponential is the crowd factor of @eq:f5-02-ricker again. In the third line the pupae run past the adults. The group found $b = 10.45$ larvae for each adult, $c_1 = 0.0173$ and $c_2 = 0.0131$ for the eggs, and $d_1 = 0.20$ [@dennis2001].

::: example ex:f5-02-beetle-step (One step in a jar)
Each jar began with $L = 250$, $P = 5$ and $A = 100$. In one treatment $c_3 = 0.35$ and $d_2 = 0.96$. The larvae after two weeks are
$$ 10.45 \times 100 \times e^{-0.0173 \times 250 - 0.0131 \times 100} = 1045 \times e^{-5.64} = 3.7. $$
The pupae are $0.80 \times 250 = 200$. The adults are $5 \times e^{-35} + 0.04 \times 100 = 4$. So the jar goes from $(250, 5, 100)$ to $(4, 200, 4)$. The next step gives $(37, 3, 50)$: with only 4 adults about, a quarter of the 200 pupae came through.
:::

## What was predicted, and what was counted

::: evidence ev:f5-02-beetles (Can a rule foretell in which jar the numbers go wild?)
*Question.* Does a real population go from rest to cycles and chaos, as the rule says, when one parameter is turned?

*Method.* The group fitted the rule to an earlier experiment and picked the settings from it. Then they set up 24 jars, in the dark at 32 °C. At each count, every two weeks for 80 weeks, they removed or added adults by hand. In this way $d_2$ was held at 0.96, and $c_3$ at one of seven values from 0 to 1. Each treatment got three jars by lot [@dennis2001].

*Control.* Three further jars, among the 24, had no change of the adults. For them the rule foretells rest.

*Result.* The rule, with its numbers fitted again to all jars, gives rest for the control and chaos at $c_3 = 0.05$. At 0.25 it gives a cycle of eight steps, at 0.35 chaos again, at 0.50 a cycle of three steps, and at 1.00 one of six. It explained about 90 percent of the variation in the larvae from one count to the next, and 98 percent for the pupae [@dennis2001].

*Rules out.* It rules out that weather or a bad place made the wild numbers. Only the treatment of the adults differed.

*Open.* The jars were kept on their course by hand, so they do not show that beetles in a mill are chaotic. And chaos is inferred and not seen: of 2,000 fits to data drawn anew from the deviations, 83.5 percent gave chaos at 0.35, and the others did not [@dennis2001].
:::

The test asked whether one rule with one set of numbers can follow eight treatments. And the setting 0.50 lies above one with chaos, and it is regular again: high, low, low, high, low, low.

::: check chk:f5-02-second-beetle-step
A jar has 37 larvae, 3 pupae and 50 adults, with $c_3 = 0.35$ and $d_2 = 0.96$. Find the pupae and the adults after one step.
:::

::: check chk:f5-02-why-hold-by-hand
Why did the group remove and add adults by hand? What would you not know if they had only watched 24 jars?
:::
