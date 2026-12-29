---
title: Exercises
---

Draw before you calculate. A pocket calculator is enough for all problems.

::: exercise exr:f5-01-name-the-part {level=1 kind=context}
You build a model of a hive of honey bees over one summer. The numbers are made up. Say for each sentence whether it gives a state variable, a solid arrow, a dashed arrow, a parameter, or something that the model may leave out.

1. "There are 12,000 workers in the hive today."
2. "Young bees come out of their cells and join the workers."
3. "Of every 100 workers, 3 die each day."
4. "The more nectar is in the combs, the more eggs the queen lays."
5. "The hive is painted blue."
:::

::: exercise exr:f5-01-tell-the-story {level=1 kind=context}
A diagram has three boxes in a row, *eggs*, *tadpoles* and *frogs*. Solid arrows go from eggs to tadpoles and from tadpoles to frogs. A solid arrow leads out of each box to nowhere.

1. Tell the story of the diagram in two or three sentences.
2. Nothing ever comes into the box of the eggs. Which arrow is missing? Is it solid or dashed, and with which sign?
3. What does the diagram say about frogs that move to another pond?
:::

::: exercise exr:f5-01-day-five {level=1 kind=computation}
Go on with @tbl:f5-01-four-days. Take $S = 72.54$, $I = 14.46$ and $R = 13.00$ for day 4.

1. Work out the new cases and the recovered people of the next day, and the row for day 5.
2. Which check tells you that you have not lost anybody?
3. On day 5, does the number of ill people grow faster or slower than on day 4? Compare the two changes.
:::

::: exercise exr:f5-01-as-large-as-the-land {level=1 kind=estimation}
Paint the map of a small town on paper. The town covers one square kilometre, and one square metre of the paper weighs 80 grams.

1. How heavy is the map with the scale of Carroll's story, a mile to the mile?
2. How heavy is it at the scale 1 to 10,000, and how large?
3. What can you no longer find on the second map? For whom is this a loss?
:::

::: exercise exr:f5-01-two-lines-six-counts {level=1 kind=data}
Here are six of the dots of @fig:f5-01-crickets, read from the graph of the Besseys [@bessey1898].

| Temperature in °C | 15.3 | 18.2 | 20.0 | 22.2 | 25.1 | 28.1 |
| --- | --- | --- | --- | --- | --- | --- |
| Chirps per minute | 97 | 112 | 128 | 150 | 167 | 197 |

1. Work out what each of the two lines, $C = 40 + 7.2(T-10)$ and $C = 45 + 8.5(T-10)$, says for the six temperatures.
2. Take the difference, count minus line, and its mean for each line.
3. The mean difference of the second line is close to zero. Does this show that the line is a good one? Look at the single differences.
4. Is it a surprise that the second line does better here?
:::

::: exercise exr:f5-01-half-a-day {level=2 kind=computation}
The step of one day was a choice. Test it.

1. Start with $S = 95$, $I = 5$, $R = 0$, and $\beta$ and $\gamma$ of the ship. Work out two steps of *half* a day.
2. Compare the result with the row for day 1 in @tbl:f5-01-four-days. In which direction does the number of ill people differ, and why?
3. The table shows what a computer gives for the whole outbreak. Is the step a mouse or a tiger? Answer for two questions of your own.

| Step | Never ill | Most ill at one time |
| --- | --- | --- |
| one day | 16.0 | 19.8 |
| half a day | 17.4 | 18.8 |
| a few seconds | 18.7 | 17.9 |
:::

::: exercise exr:f5-01-mice-and-tigers {level=2 kind=data}
Somebody has run the ship again and again, each time with one change. The numbers are made up.

| What was changed | Never ill | Most ill at one time |
| --- | --- | --- |
| nothing | 16 | 20 |
| two halves that meet seldom | 16 | 15 |
| one ill person at the start and not five | 17 | 17 |
| people are ill for 2 days and not 2.5 | 29 | 12 |

1. The doctor of the ship asks: "How many beds must I have ready?" Order the three changes by how much they matter for this question.
2. The captain asks: "How many people will be spared?" Order them again.
3. The ship has six beds. Which quantity would you measure first, and why?
:::

::: exercise exr:f5-01-nobody-gets-lost {level=2 kind=derivation}
1. Show from @eq:f5-01-ship-rates that $S + I + R$ does not change as time goes on. Say in words what cancels.
2. Now the ship lies in a port. Each day $a$ healthy people come on board, and nobody leaves. Which of the three equations gets a new term? Write it down with its unit.
3. How does $S + I + R$ change now? Check with $a = 0$.
:::

::: exercise exr:f5-01-the-circle-at-rest {level=2 kind=derivation}
In @ex:f5-01-where-it-settles the outbreak with loss of protection came to rest at $I = 10$. Do it with letters.

1. Write the equations for $\mathrm{d}I/\mathrm{d}t$ and $\mathrm{d}R/\mathrm{d}t$ with the arrow $\omega R$ from $R$ to $S$.
2. Set both to zero, with $I$ above 0, and show that at rest
$$ I = \frac{\omega}{\gamma + \omega} \, \Bigl( N - \frac{\gamma N}{\beta} \Bigr). $$
3. Put in the numbers of the ship. Then try $\omega = 0$. Which old result do you find again?
4. For which $\beta$ does the formula give a number below zero, and what does this mean?
:::

::: exercise exr:f5-01-your-garden {level=2 kind=computation}
Your garden has its own crickets. On two evenings you count 70 chirps per minute at 14 degrees and 160 at 24 degrees. The numbers are made up.

1. Find the line through these two points in the form $C = C_0 + b\,(T - 14)$. What are the units of $C_0$ and $b$?
2. Predict the chirps at 20 degrees.
3. At which temperature does your line reach zero? Do you believe it?
4. On the third evening you count 125 at 20 degrees. What do you say about your model now, and what do you *not* say?
:::

::: exercise exr:f5-01-a-hundred-newcomers {level=2 kind=data}
It is day 14 on the ship: $S = 19.4$, $I = 6.1$ and $R = 74.5$. In a port 100 healthy people come on board who have never had the cold. Two explanations are open. In yours the cold is as strong as ever and only lacks new victims. In your friend's story it has grown weak, and each ill person now infects 0.155 others in a day, whoever they are. All numbers are made up.

1. Work out the number of ill people one day later in each of the two stories.
2. After a week the calculation gives 8.0 ill people in your story and 0.9 in your friend's. The notebook of the ship says 9. What do you conclude?
3. Why could the first 14 days not decide this?
4. What if the notebook had said 4?
:::

::: exercise exr:f5-01-a-headline {level=2 kind=context}
A newspaper writes: "Computer has found it: herons are to blame for the end of the frogs." The study behind it has a model with two boxes, herons and frogs. Its curve fits the counts of frogs of ten years well.

1. Which use of a model does the headline claim, and which one does the study support so far?
2. Name another explanation that could give the same curve.
3. Which measurement would tell the two apart?
4. Write a fair headline.
:::

::: exercise exr:f5-01-green-pond {level=2 kind=context}
Duckweed floats on a pond. Its small fronds make new fronds. They die, and they take the light from the algae in the water below. Algae and duckweed both live on nitrogen that is dissolved in the water, and dead plants give it back.

1. Your question is "when is the pond covered?" Draw a diagram with as few boxes as you can.
2. Your question is now "why did the water turn clear?" Which boxes and arrows do you add?
3. Mark in the second diagram each influence with its sign.
4. Choose a time step for each of the two, and give a reason.
:::

::: exercise exr:f5-01-six-boxes {level=3 kind=computation}
Split the ship into two halves, A and B, with 50 people each. Of every 20 meetings of a person, 19 are with people of the same half and one is with somebody of the other. At the start five people of half A are ill and nobody else, and $\beta$ and $\gamma$ are those of the ship.

1. Draw the diagram with six boxes and all solid and dashed arrows.
2. Write the rule for the new cases of one day in half A and in half B.
3. Work out the first day. Compare the new cases of the whole ship with the 3.8 of the simple model, and explain the difference.
4. Test your rule: what must come out when ten of every 20 meetings are in the other half?
:::

::: exercise exr:f5-01-three-models-one-tree {level=3 kind=context}
Choose one living thing that you can visit: a tree, a pond, an ant trail, a bird feeder.

1. Write down three questions about it, of which one asks for a description, one for a prediction and one for an explanation.
2. Draw the smallest diagram that could answer each. The three may differ.
3. For the third one, write a list of assumptions and mark the tiger.
4. Say which one measurement would show that your third model is wrong. Keep the sheet for the last chapter of this volume.
:::
