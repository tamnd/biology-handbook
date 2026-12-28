---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: was the choice made before the data or after, and would another team be able to check it?

::: exercise exr:f4-16-three-things {level=1 kind=context}
A friend is about to start an experiment. Name the three things a written plan should fix before any data are collected, and say in one sentence what fixing each one protects.
:::

::: exercise exr:f4-16-count-sixty {level=1 kind=computation}
A team runs 60 tests on one data set, each at a line of 1 in 20. No treatment has any real effect.

1. About how many of the 60 tests do you expect to come out significant by chance?
2. Say why reporting only the significant ones gives a false picture.
:::

::: exercise exr:f4-16-which-are-phacking {level=1 kind=context}
For each practice below, say whether it is p-hacking and why.

1. Trying three ways to score the result and reporting the one with the smallest p value.
2. Collecting data until the p value drops below the line, then stopping.
3. Running the one test named in the plan and reporting its p value, large or small.
:::

::: exercise exr:f4-16-missing-numbers {level=1 kind=context}
A report says only that a treatment had a statistically significant effect. Name two things a reader still cannot tell from that, and say which one number would supply each.
:::

::: exercise exr:f4-16-harking-define {level=1 kind=context}
In your own words, say what HARKing is, and give one sign in a paper that might suggest a hypothesis was chosen after the results rather than before.
:::

::: exercise exr:f4-16-forking-paths {level=2 kind=computation}
An analysis has three forks, each with two branches: mean or median, keep or drop an outlier, and all animals or split by sex.

1. How many whole paths through the three forks are there?
2. If the treatment does nothing, the chance that any one path comes out significant is 1 in 20. Roughly what is the chance that at least one of the paths comes out significant, if you could walk them all?
3. Say what this shows about reporting only the path that passed.
:::

::: exercise exr:f4-16-two-intervals {level=2 kind=data}
Two treatments each come out significant against a line of no effect. The first has an effect of 3 units with a 95 percent interval from 2.5 to 3.5. The second has an effect of 3 units with a 95 percent interval from 0.1 to 5.9.

1. Say what each interval tells you about how sure you are of the size of the effect.
2. Say which result you would trust more to act on, and why.
3. Both reports use the same word, significant. Explain why that word hides this difference.
:::

::: exercise exr:f4-16-same-p {level=2 kind=data}
Two studies test the same drug and each reports a p value of 0.03. The first measured 1,000 patients and found a drop in blood pressure of 1 millimetre of mercury, with an interval from 0.1 to 1.9. The second measured 40 patients and found a drop of 12 millimetres of mercury, with an interval from 1 to 23.

1. Say in words what each study found, using the effect and its interval.
2. Explain why the matching p values do not mean the two studies say the same thing.
3. Say which study, if either, gives a reason to change how patients are treated, and why.
:::

::: exercise exr:f4-16-write-a-plan {level=2 kind=context}
A gardener wants to test whether a seaweed feed makes tomato plants yield more fruit than plain water.

1. Write a short plan that fixes the question, the one comparison, the measured outcome, the number of plants in each group, and the line for significance.
2. Say which parts of your plan guard against p-hacking, and how.
3. Name one thing the gardener might notice while looking at the data that would belong in a later study, not in this one's result.
:::

::: exercise exr:f4-16-peeking {level=2 kind=context}
A team collects data one animal at a time and runs its test after each new animal, stopping the first time the p value falls below the line.

1. Say why this habit makes a false alarm more likely than a single test at a fixed sample size.
2. Explain what the plan should fix instead to stop it.
3. Name the chapter of this volume that says how to choose the sample size in advance.
:::

::: exercise exr:f4-16-judge-headline {level=2 kind=context}
A news headline reads: "Study finds coffee drinkers live longer." The study measured forty foods and drinks and tested each against lifespan, and coffee was the one that came out significant.

1. Say why the significant result for coffee is weak evidence on its own.
2. Say what the report would need to show for the coffee result to carry its stated false-alarm rate.
3. Explain how a reader could tell this story apart from a study that set out to test coffee on its own.
:::

::: exercise exr:f4-16-registered-report-design {level=3 kind=context}
A laboratory plans a registered report, in which the journal reviews the plan before any data are collected and agrees to publish the result whatever it is.

1. Describe what the laboratory submits before it collects data, and what it submits after.
2. Explain how this removes the garden of forking paths and the telling of the story as a prediction.
3. Explain how it also stops a no-effect result from being left unpublished, and why that matters for the record of a whole field.
:::

::: exercise exr:f4-16-replication {level=3 kind=context}
A large project repeated 100 published studies with samples planned to be large enough to find the first effects. Fewer than half gave a significant result the second time, and the average effect was about half the size first reported.

1. Give two reasons, from this chapter, why the second round found smaller and fewer effects than the first.
2. Explain why this does not, on its own, mean the first studies were dishonest.
3. Say what had to be true of the first studies for the project to be able to repeat them at all.
:::

::: exercise exr:f4-16-harking-paper {level=3 kind=context}
Find a paper, a news story or a textbook claim that reports a single significant result from a study that measured many things.

1. Say what was measured, how many outcomes were tested, and which one was reported.
2. Judge whether the report shows signs of p-hacking or HARKing, giving the signs you used.
3. Describe the plan the authors could have preregistered, and say what a reader would then be able to check.
:::

::: exercise exr:f4-16-preregister-your-own {level=3 kind=data}
Take a small question you can measure yourself, such as whether a paper plane with folded wingtips flies further than one without.

1. Before you throw anything, write a plan that fixes the comparison, the outcome, the number of throws for each design, and the line for significance.
2. Collect the data, run only the planned comparison, and report the effect with a rough interval.
3. Write two or three sentences on anything you noticed while looking at the data, label it as found after the fact, and say what a fresh study would need to do to test it.
:::
