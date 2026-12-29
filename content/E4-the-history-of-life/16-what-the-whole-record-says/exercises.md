---
title: Exercises
---

Work on paper first. Where numbers are made up, the text says so. The answers are in the solutions.

::: exercise exr:e4-16-three-kinds {level=1 kind=computation}
A made-up sea has three kinds of shells with the shares 0.6, 0.3 and 0.1.

1. What is the mean number of kinds in one draw?
2. And in three draws?
3. Which kind do you most probably miss in three draws, and with what chance?
:::

::: exercise exr:e4-16-five-new-genera {level=1 kind=data}
Here are five made-up genera with their first and last stages: P 1 to 4, Q 1 to 2, R 2 to 3, S 3 to 4, T in 2 only.

1. How many genera lived in each of the stages 1 to 4?
2. What share of the genera that entered stage 3 was lost in it?
3. A new find of Q comes from stage 3. Which of your numbers change?
:::

::: exercise exr:e4-16-three-paces {level=1 kind=computation}
Three stages from the data of this chapter [@pbdbmarine2026]:

| Stage | Genera that entered | Not found again | Length, million years |
| --- | --- | --- | --- |
| Capitanian (Permian) | 1,565 | 270 | 4.4 |
| Norian (Triassic) | 1,105 | 325 | 21.6 |
| Serravallian (Neogene) | 3,299 | 340 | 2.2 |

1. Work out the share lost in each, and the percent for each million years.
2. Order the three by share and then by pace. What has happened to the order?
:::

::: exercise exr:e4-16-mend-the-sentence {level=1 kind=context}
Say in one line what is wrong with each sentence, and write a better one.

- "Fishes grew legs to conquer the land."
- "The first bird lived 150 million years ago."
- "Bacteria are lower forms of life that evolution left behind."
- "The snail *Turritella* is the commonest fossil of the Paleogene, so it was the commonest animal."
:::

::: exercise exr:e4-16-last-look-at-the-strip {level=1 kind=estimation}
On the strip of ten metres one centimetre stands for 4.54 million years.

1. How far from the end lie the first great loss (443.1 million years) and the greatest one (251.9)?
2. The bones of Jebel Irhoud are 315,000 years old. How far from the end is that, in millimetres?
3. A stage of the time chart lasts some 5 million years. How wide is a line that you may draw for it?
:::

::: exercise exr:e4-16-alive-or-not {level=2 kind=data}
Four made-up genera and stages 1 to 5, where 5 is the youngest. W has a fossil in stage 2 and lives today. X has fossils in 1 and 3. Y has a fossil in 4 and lives today. Z has fossils in 2 and 3.

1. Count the genera in each stage as Sepkoski would, with the living ones counted up to today.
2. Count again with fossils only: from the first to the last fossil.
3. In which stages do the counts differ, and what is the name of the effect?
:::

::: exercise exr:e4-16-with-a-push {level=2 kind=computation}
Play the game of the wall with 64 counters on step 1. This time there is a push: in each round three of four counters on a step go up and one of four goes down, or stays if it is at the wall.

1. Work out rounds 1, 2 and 3 and the mean step after each.
2. Compare the mean, and the share of counters on step 1 after round 3, with the game without a push.
3. Which of the two would you look at in real data to tell the games apart?
:::

::: exercise exr:e4-16-two-shores {level=2 kind=context}
You want to know which of two shores near you has more kinds of shells lying on the sand. Plan the count. Say what one "find" is, how you make the effort equal, how large your samples are, and what else could make a difference. Nothing is taken away, and you stay off rocks that waves can reach.
:::

::: exercise exr:e4-16-rule-of-three {level=3 kind=derivation}
A kind has the share $p$ of all finds.

1. Write the smallest number of draws $n$ after which the chance to have missed it is at most 5 percent, as a condition on $n$ and $p$.
2. Find $n$ for $p = 0.01$ and for $p = 0.001$.
3. Compare $n \times p$ in both cases, and state a rule of thumb.
4. After 3,000 finds from a bed you have seen no fish. What can you say about fishes in it, and what not?
:::

::: exercise exr:e4-16-the-next-draw {level=3 kind=derivation}
Let $M(n)$ be the mean number of kinds in $n$ draws, as in @prop:e4-16-more-draws-more-kinds.

1. Show that one more draw adds $\sum_i p_i (1 - p_i)^n$ to the mean.
2. Compute this for $n = 0$ and $n = 10$ in the sea with the shares 0.5, 0.3, 0.15 and 0.05.
3. Show that the gain never grows when $n$ rises. What shape does this give the curve of kinds against draws?
4. In your collection the last 100 finds brought one new kind. How can this help you to decide whether to go on?
:::

::: exercise exr:e4-16-silent-millions {level=3 kind=estimation}
About 175 fossil species of coelacanths are known. The oldest are at least 411 million years old, and the youngest fossils about 66 million [@clement2024].

1. How many species is that for each million years, on average?
2. Suppose that this pace had gone on after 66. How many species would you expect to have found by now?
3. Suppose that each million years has an even chance to leave no species. What is the chance that 66 in a row leave none?
4. So what must have changed? Give two ideas, and a find that would speak for one of them.
:::

::: exercise exr:e4-16-the-unchanged-shrimp {level=3 kind=context}
A headline (made up) says: "Shrimp has stopped evolving: unchanged for 200 million years." In the report you read this. There are three fossils from one quarry. The outline of the shield is like that of a living shrimp, and legs and gills are not preserved. No genes were read. An ash above the bed gave 199 ± 2 million years.

Use the eight questions. Write a reply of six sentences. Say what is seen, what is inferred and what the age is. Say which part of the headline falls, which version could stand, and what you would measure next.
:::
