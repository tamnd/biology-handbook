---
title: Bodies differ
---

Around 1950 the United States Air Force measured 4,063 of its flying men, to plan clothing and seats. Gilbert Daniels, who worked on these numbers, asked a simple question. How many of the men are average?

Daniels took ten measures that matter for clothing, such as height, chest and sleeve. A man counted as average in a measure when he was in the middle band, which holds 25 to 30 in 100 of all. Then he let the men pass one gate after the other. The gate of height let 1,055 through. After the chest 302 were left, after the sleeve 143, then 73, 28, 12, 6, 3 and 2. After the tenth gate nobody was left. Of 4,063 men not one was average in all ten [@daniels1952].

::: example ex:a2-16-ten-gates (Is it a surprise that nobody was left?)
Suppose that each gate lets 30 in 100 pass and that the ten measures have nothing to do with each other. Then the share that passes all ten is
$$ 0.3^{10} = 0.0000059 $$
and of 4,063 men $4063 \times 0.0000059 = 0.024$ would be left. So one man who passes all ten would already be a surprise.

*What the count adds.* Three gates should leave $0.3^3 \times 4063 = 110$ men, and there were 143. Tall people do tend to have long arms. So the measures are linked, and still the link is far too weak to save the average man.
:::

Notice who was measured: flying men, and no woman. A mean of these men would fit a woman even less than it fits them.

## Twenty-one people, one training

Now to the second prediction. In Kingston in Canada, Jacob Bonafiglia, Brendon Gurd and co-workers trained 21 adults, nine men and twelve women, four times a week for three weeks. Before and after, each one cycled to the limit while the oxygen use was measured. The highest value that a person reaches is called the [[maximal-oxygen-uptake>]] [@bonafiglia2016].

The mean rose by 120 millilitres a minute. A newspaper could write: "Three weeks of cycling make you fitter." Look at @fig:a2-16-people-dots before you believe the sentence.

::: figure fig:a2-16-people-dots {fig=a2-16-people-dots width=1 alt="Two rows of dots over one axis, the change of the highest oxygen uptake from minus 400 to plus 1,000 millilitres a minute. Each dot is a person and stands in a step of 100. Upper row, steady cycling, from left to right: 1 dot from minus 300 to minus 200, 3, 3, 2 from 0 to 100, 7 from 100 to 200, 2, 1, 1, and one far to the right from 900 to 1,000. Lower row, short sprints: 1 dot from minus 400 to minus 300, 1, 2, 4, 3 from 0 to 100, 3, 3, 1, 2, none, and 1 from 600 to 700. A grey band around zero, 107 to each side, marks the error of the test. A small triangle marks the mean of each row, 120 and 90."}
The same 21 people after two kinds of training, three weeks each. Each dot is one person, placed in a step of 100 mL a minute. The grey band is the error of the test, and the triangles are the means. Two people, at 101 and $-103$, stand inside the band. Data of Bonafiglia and co-workers [@bonafiglia2016].
:::

The grey band needs a word. If you test the same person twice in one week, the two numbers differ, although the person is the same. The researchers measured this with eight other people. A change of less than 107 mL a minute could be nothing but this error. So count only the dots outside the band. After steady cycling 11 people had gained more than the error, 6 lay within it, and 4 had lost more. So the answer to the prediction is *about half*.

One dot stands far away, at 956. Is this the best answer of the study? In the table of the paper this person had a start value far below the other tests of the same person. So the first test may have gone wrong. One such dot moves a mean. Without it the mean of the other twenty is $(21 \times 120 - 956)/20 = 78$ and not 120. The dot belongs in the picture, and so does the doubt.

## Is it the person?

The four people who lost are easy to name: "non-responders". Many reports use the word as if it named a type, like a blood group. Can that be right?

::: evidence ev:a2-16-same-person-twice (Does a person who gains little from one training gain little from every training?)
*Question.* Is a small gain a fixed feature of the person, or does it go with the kind of training and with chance?

*Method.* The same 21 people did both trainings, with a pause of about three months in between. One was steady cycling for 30 minutes. The other was eight sprints of 20 seconds with short rests. Chance decided who began with which [@bonafiglia2016]. If the gain is a fixed feature, the people below the band should be the same both times.

*Control.* Each person is their own control, so age, sex and genes are the same in both rows. The random order keeps the season and the practice from helping one training only.

*Result.* Four people were below the band after the steady cycling and three after the sprints. *Nobody* was below it both times. Three of the four who had lost with steady cycling gained with sprints. Five of the 21 gained more than the error in both.

*Rules out.* That the word "non-responder" after one test names a lasting type.

*Open.* There was no group that did not train at all. So we do not know how wide the dots would spread by themselves in three weeks. And 21 people are few: @exr:a2-16-empty-box asks how often the empty box would come by chance.
:::

That does not mean that people are all alike. In another study 481 adults from 98 families trained in the same way for 20 weeks. They gained 400 mL a minute on average. Some gained next to nothing, and some more than a litre. The gains varied 2.5 times as much between families as within them [@bouchard1999]. A family shares genes, and it also shares a kitchen and a street. So this shows that something runs in families, and does not say what.

## Read the dots yourself

::: lab lab:a2-16-read-the-dots (Read the dots of 21 people) {kind=data data=training-twenty-one minutes=60}
*Question.* How much of what you see in 21 dots survives when all you are told is the mean?

*Your prediction.* Write down how far you think that the mean moves when the person with the largest gain is left out: not at all, a little, or by a third.

*You need.* Paper with squares, a pencil, a calculator, and the files `change-in-steps.csv` and `both-programmes.csv` of the data set. This lab is reading and counting only. Nobody trains and nobody is tested.

*Work.*

1. Draw an axis from $-400$ to 1,000 in steps of 100. Put one dot for each person of the steady cycling into the right step. Check that you have 21.
2. Give each dot the value of the middle of its step, for example 150 for the step from 100 to 200. Calculate the mean.
3. Leave out the dot in the last step and calculate the mean again.
4. Do steps 1 and 2 for the sprints, on the same axis, below the first row.
5. Open the second file. Draw a table with three rows and three columns, "more", "within the error" and "less", and fill in the people. Add up each row and each column.
6. Show a friend the two means and nothing else. Ask what the friend thinks happened to the 21 people. Then show the dots.

*What you should see.* The mean from the steps comes out near the true mean of 120, and it falls by about a third without the last dot. In the table of step 5 the box "less, less" is empty.

*What could be wrong.* A step hides where in the step a person lies, so your mean is off by some millilitres. The box "less, less" would be rare by chance too: @exr:a2-16-empty-box asks how rare.

*Next.* Look in a newspaper for a sentence such as "training raises" or "coffee lowers". Find the paper and see whether it shows a dot for each person.
:::

## How to measure a person at home

The largest study of how much energy people use has 6,421 of them, from 8 days to 95 years old, from 29 countries, and 64 in 100 were women and girls [@pontzer2021]. None of them lived in a laboratory. They drank a small glass of water with two heavy marks, and gave samples of body water some days later.

You have met the reason. In @sec:one-breath-to-a-leg-muscle heavy oxygen moved from the water of the body into the carbon dioxide of the breath. Heavy hydrogen cannot do that. It leaves with water only. So the heavy oxygen leaves faster than the heavy hydrogen, and the *difference* tells how much carbon dioxide went out. From this follows the energy. Lifson and co-workers did it in small animals, and in 1982 Schoeller and van Santen tested it in people [@westerterp2017].

The result has two halves. The first half is a rule. Larger bodies use more energy, and muscle and organs count for more than fat. The second half is a spread. People of the same size, sex and age still differed by more than 20 in 100, upward and downward [@pontzer2021]. No table of the energy that "a person" needs can know that about you.

## Three questions for each number

So what is a mean good for? It is the best single guess when you know nothing else. The reference man of \qty{73}{kg} and the reference woman of \qty{60}{kg} let two people calculate the same thing and compare [@icrp89]. A mean also shows an effect that no single person can show. But it is a tool and not a person. When a sentence begins with "the body", ask three things.

1. *Who was measured?* How many people, of what age, women or men, ill or well?
2. *How far apart were they?* Look for the dots, the range or the standard deviation.
3. *How often was each one measured?* Without the error of the test you cannot tell a change from noise.

Go back to the three tables of this chapter with these questions. You will find eighteen soldiers, 27 young men in bed, ten children, nine women and nine men, and a few mice. This is what is known, and it is good work. It is not everybody.

::: check chk:a2-16-mean-of-dots
Two groups of 21 people have a mean gain of 100 mL a minute. In the first all gain between 90 and 110. In the second ten gain nothing and the others gain about 190. What would you tell a person who asks "Will it work for me?" in each case?
:::

::: check chk:a2-16-two-marks
A person drinks water with both heavy marks and then drinks ordinary water all day. Both marks get thinner. Why does this not spoil the measure of carbon dioxide?
:::
