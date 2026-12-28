---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each new thing ask first: what was there before? Then look for the copy, the switch or the old part.

::: exercise exr:e1-14-three-answers {level=1 kind=context}
Sort each case under *copy*, *switch* or *old part with a new effect*. A case may fit two of them. Give one reason for each.

1. The green pigment of the human eye.
2. Lactase in adults of a herding family in Kenya.
3. The anvil in the ear of a bat.
4. The use of citrate in air by *E. coli*.
5. The two *En1* genes of the zebrafish.
:::

::: exercise exr:e1-14-swap-counts {level=1 kind=computation}
One X chromosome carries 3 copies of a gene in a row and its partner carries 4.

1. They cross over after copy 3 of the first and after copy 1 of the second. How many copies does each product have?
2. What is the largest number of copies that one product can get from a single swap in this row? What does the other product have then?
3. Can one unequal swap raise the mean number of copies in a population? Use @prop:e1-14-copies-conserved.
:::

::: exercise exr:e1-14-peaks-apart {level=1 kind=data}
The best wavelengths of the human pigments are \qty{419}{nm}, \qty{531}{nm} and \qty{558}{nm}.

1. How far apart are blue and green, and how far apart are green and red?
2. Which pair do you expect to have the more similar proteins? Compare with the percentages in @sec:a-copy-by-mistake.
3. A person has no working green gene. Which colours will this person mix up, and why does yellow against blue still work?
:::

::: exercise exr:e1-14-monkey-daughters {level=1 kind=context}
In many monkeys of South America the X chromosome has only one place for a red or green pigment. But the gene there comes in several forms, and each form takes up another wavelength best. The gene for blue lies on another chromosome.

1. How many kinds of cone can a male have? How many can a female have at most?
2. A mother carries two different forms, and the father has the same form as one of hers. What share of their daughters has three kinds of cone? What share of their sons?
3. In the howler monkey the gene was copied. What changed for the males?
:::

::: exercise exr:e1-14-order-the-jaws {level=1 kind=context}
In an example with made-up fossils, four jaws are found.

- Jaw P: one jaw joint, between the articular and the quadrate.
- Jaw Q: the two small bones lie in the ear, free of the jaw.
- Jaw R: two joints side by side.
- Jaw S: one joint, formed by the tooth-bearing bone. The small bones hang on a rod.

1. Put the jaws in the order that @sec:old-parts-with-new-effects would predict.
2. The rock with jaw S turns out to be older than the rock with jaw R. Does this refute the order? Give one harmless explanation.
3. Which find would be a serious problem for the claim?
:::

::: exercise exr:e1-14-seven-of-nine {level=2 kind=computation}
The stretch of 501 letters from the sea fish lit up the pelvis in 7 of 9 fish. The stretch from the lake fish did so in 0 of 8.

1. Give both shares in percent.
2. Suppose that the two stretches do the same, and that 7 glowing fish are dealt at random among the 17. The chance that all 7 fall in the first group is $\frac{36}{19448}$. Write it as "1 in so many".
3. Why did two of the nine fish not glow, although their stretch works? Give one possible reason.
:::

::: exercise exr:e1-14-better-control {level=2 kind=context}
In the main test on sticklebacks the injected fish were compared with brothers and sisters that did not carry the DNA. A critic says: "Perhaps the needle or any added DNA makes spines grow."

1. Which group of fish would you add to answer the critic?
2. What result would support the critic, and what result would not?
3. Fish without spines never grew any in the comparison group. Which other doubt does this group remove?
:::

::: exercise exr:e1-14-one-origin-or-four {level=2 kind=context}
Four letters near the lactase gene keep it on in adults. Around each letter lies a long stretch of neighbouring letters.

1. Suppose that all carriers of one letter share the same long stretch. What does this say about the number of times that this letter arose, and about how long ago?
2. The stretch around the letter from Europe differs from the stretches around the letters from East Africa. Which story does this rule out?
3. Many herders of Central Asia drink milk without a known letter. Give two explanations, and a test for one of them.
:::

::: exercise exr:e1-14-third-replay {level=2 kind=computation}
In the third experiment of Blount and his co-workers there were 2800 cultures, 200 from each of 14 time points. Ten of these time points were generation 20,000 or later. Eight cultures gave citrate eaters, and all eight were from these ten time points.

1. If every culture has the same chance, what is the chance that one citrate eater falls in the ten late time points?
2. What is the chance that all eight do?
3. Compare with the second experiment in @sec:a-copy-beside-a-new-switch. What does the third one show when you look at it without the others, and what do all of them show together?
:::

::: exercise exr:e1-14-pit-and-hole {level=2 kind=computation}
A made-up snail has a pit eye that is \qty{2}{mm} from the opening to the cells. The opening is \qty{1}{mm} wide.

1. How large is the blur, in radians and in degrees?
2. Over many generations the opening narrows to \qty{0.5}{mm}. What happens to the blur, and what happens to the light that comes in?
3. In which place would the wide opening be the better one: on a sunny shore or in dark water? What would a lens change?
:::

::: exercise exr:e1-14-other-step {level=2 kind=computation}
The model of Nilsson and Pelger needs 1829 steps of 1 percent. The whole change is a factor of about 80 million.

1. How many steps of 0.5 percent give the same factor? How many steps of 10 percent? Use $n = \log F / \log(1 + c)$.
2. The time in generations came from the change in each generation, 0.00005, and not from the size of the steps. What happens to the 364,000 generations when you count in steps of 0.5 percent?
3. A web page says: "The eye needed exactly 1829 mutations." Correct it.
:::

::: exercise exr:e1-14-ice-clock {level=2 kind=estimation}
In an example with made-up data, two stretches of DNA, one from an antifreeze gene and one from the old gene, differ at 14 of 400 places. In related fish, two such stretches grow apart by 0.25 to 0.7 percent in a million years.

1. What percentage of the places differ?
2. Between which two ages does the copying lie?
3. The sea froze 10 to 14 million years ago. Do the numbers agree with an antifreeze that arose at that time? Do they show that the cold was the cause?
:::

::: exercise exr:e1-14-count-the-steps {level=3 kind=derivation}
A length grows by the share $c$ in each step, so that after $n$ steps it has grown by the factor $F = (1 + c)^n$.

1. Derive $n = \log F / \log(1 + c)$.
2. For small $c$ the natural logarithm of $1 + c$ is close to $c$. Use this to show that half the step size needs about twice as many steps.
3. In each generation the change is $r = h \times i \times v$, where $h$ is the inherited part, $i$ the strength of selection and $v$ the spread. Show that the number of generations is close to $\ln F / (h \, i \, v)$, and that it does not depend on $c$.
4. Use part 3 with $F = 80$ million, $h = 0.50$, $i = 0.01$ and $v = 0.01$. Which of the three numbers would you most like to see measured in a living animal?
:::

::: exercise exr:e1-14-is-it-a-new-gene {level=3 kind=context}
A team says that it has found a human gene that arose from DNA that coded for nothing, after our line and the line of the chimpanzee split.

1. What must the team show about the same stretch of DNA in the chimpanzee and in the gorilla?
2. Which other explanations must it rule out? Think of a gene that was lost in the relatives, and of relatives that were not recognised.
3. The stretch is copied into RNA in human cells. Why is this not enough to call it a gene with a work?
4. Write the design of one experiment that could show that the gene does something. Name the control and the result that would change your mind.
:::

::: exercise exr:e1-14-two-citrate-stories {level=3 kind=context}
In Lenski's flasks one population of twelve could use citrate in air after more than 30,000 generations. In the later experiment of Van Hofwegen and co-workers the same species did so in as few as 12 generations.

1. Which conditions differed? Make a table with two rows, one for each experiment.
2. One group speaks of history, and the other says that the change is not rare. Can both be right? Explain with the difference between how often a change *arises* and whether it *spreads*.
3. Which result of @ev:e1-14-replay is still hard to explain if history does not matter at all?
4. Plan a comparison that would separate the two ideas. You may use frozen cells from any generation and either way of feeding. Say what you count and what each idea predicts. It is a plan on paper only.
:::
