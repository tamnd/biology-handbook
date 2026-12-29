---
title: Harvey counts the blood
---

A thin book of 72 pages in Latin came out in Frankfurt in 1628, with a page and a half of printing errors listed in it. The author was far away in London and wrote in a hand that was hard to read [@power1897]. Its title in English is *An Anatomical Exercise on the Motion of the Heart and Blood in Animals*. William Harvey was fifty. He had studied at Padua, worked at St Bartholomew's Hospital, and gave lectures on anatomy.

He begins with what he does not claim. For the way through the lungs he cites Colombo, and even Galen. What comes next, he writes in chapter 8, is so new that he fears to have all people as his enemies [@harvey1847].

## The question

What set him thinking, he says, was the size of things. The heart's rooms are large and the vessels wide. In Galen's scheme the liver makes the blood from food, and the parts use it up. So Harvey asked a question that we have found in nobody before him in this story: how much is it?

He could not measure the blood that a living heart sends out. So he took low values and saw how far they carry. @fig:f9-02-sum-strip shows the four steps.

::: figure fig:f9-02-sum-strip {fig=f9-02-sum-strip width=1 alt="Four panels. Panel a, the room: a large round chamber, 2 ounces. Panel b, one stroke: a small red ball inside the outline of the chamber, 1 drachm. Panel c, half an hour: a grid of ten by ten squares, each for ten strokes, 1,000 strokes. Panel d, the sum in pounds: a red bar of 10.4 for the heart beside a grey bar of 4 for a sheep."}
Harvey's sum for a human heart, in his units, with his smallest value. One drachm is a sixteenth of two ounces. **(d)** sets it beside the blood of a sheep, at most four pounds, which he had tested himself.
:::

First the room: a left ventricle holds, let us say, two ounces. In a dead body he had found more. Then the stroke: a fourth of that, or a fifth, a sixth, an eighth. In the sums he goes down to one drachm, which is even less than his eighth. Then the count. In half an hour the heart makes more than a thousand strokes, in some people two, three or four thousand [@harvey1847].

His units are those of a pharmacy: an ounce has eight drachms, and a pound has twelve ounces. Fill in @tbl:f9-02-harveys-table yourself.

| Blood at one stroke | 1,000 strokes, in ounces | In pounds and ounces |
|---|---|---|
| 1 drachm | 125 | 10 pounds 5 ounces |
| 2 drachms | 250 | ? |
| half an ounce | ? | ? |
| 1 ounce | ? | ? |

: Harvey's sums for half an hour with 1,000 strokes [@harvey1847, p. 49]. The first row is done. The other rows are yours. {#tbl:f9-02-harveys-table}

::: example ex:f9-02-one-drachm (The smallest of his sums)
Take one drachm at a stroke and 1,000 strokes in half an hour:

$$\frac{1000}{8 \times 12} = 10.4$$

So the heart sends out 10.4 of his pounds, or 10 pounds 5 ounces, in half an hour. If his pound was the pharmacy pound of 373 g, which we assume, this is 3.89 kg.
:::

Then he compares it with an animal that he had bled. A sheep holds no more than four pounds of blood. With only a scruple at a stroke, a third of a drachm, its heart sends out about three and a half pounds in half an hour. So in half an hour, or an hour, or in the worst case a day, all the blood has gone through the heart. This is more than the food could give and more than the vessels can hold [@harvey1847].

Where does it go? It cannot pile up, because the arteries would burst. It cannot be used up, because no animal eats that much. It cannot flow back into the heart, because the valves shut behind it. One answer is left: "it is absolutely necessary to conclude that the blood in the animal body is impelled in a circle, and is in a state of ceaseless motion" [@harvey1847, p. 68].

::: definition def:f9-02-quantity (The argument from quantity) {lean="none: a form of argument in words"}
An **argument from quantity** takes the numbers that a theory needs, gives each of them the value that is kindest to the theory, and shows that the result still cannot be true.
:::

Harvey did not need a good value of the stroke. He needed one that his opponent must accept as low. An error does no harm when it goes against your own case.

## Check the checker

Harvey says that in every one of his cases half an hour gives more blood than the whole body holds. Is this true for his smallest row? Blood is about 8 percent of the mass of an adult [@openstaxblood]. For 70 kg this is 5.6 kg, and his smallest sum is 3.9 kg. So half an hour is not enough. For one hour it is 7.8 kg, and the argument holds: food would have to make all the blood again in each hour.

::: check chk:f9-02-which-way-the-error
With half an ounce at a stroke, Harvey's amount was too small by a factor of about five, and his count of strokes by about two. Do these errors make his argument weaker or stronger? What if both had been too large?
:::

## The sum in litres

Now the same sum with the numbers of today. A resting heart sends out about 70 mL at a stroke, and it makes between 60 and 100 strokes in a minute [@openstaxcardiac]. We take 70 as a round value at rest. In the daily life of 66,788 people, sitting and moving, a telephone camera counted \num{human-heart-rate} [@avram2019].

| Time | Strokes | Litres |
|---|---|---|
| 1 stroke | 1 | 0.070 |
| 1 minute | 70 | 4.9 |
| 1 hour | 4,200 | 294 |
| 1 day | 100,800 | 7,056 |

: The blood that a resting heart sends out, with 70 mL at a stroke and 70 strokes a minute. {#tbl:f9-02-litres}

::: example ex:f9-02-one-hour (One hour in litres)
In one hour the heart sends out

$$70 \times 60 \times 0.070 = 294$$

litres. A litre of blood has a mass of 1.06 kg, so this is about 312 kg, more than four times the mass of a person of 70 kg.
:::

That is a bath full in an hour. Compare it with your guess from the first page. And with about five litres of blood, one round takes about one minute.

::: simulation sim:f9-02-harvey (Strokes in, litres out) {sim=harvey}
The program `harvey` multiplies the strokes of a heart by the blood of one stroke. There is no chance in it. It starts with 70 strokes a minute of 70 mL, round values for a heart at rest [@openstaxcardiac], and with 5 L of blood in the body. In one minute the heart sends out 4.9 L. In one hour it sends out 294 L, 58.8 times the blood that the body holds. As much blood as the body holds goes through the heart in 61 seconds. In one day the sum is 7,056 L, and a person takes in about 3 L of food and drink, a round number that we chose. The program also asks how small a stroke may be. With only 1.19 mL at each stroke, all the blood would still go through in one hour. So Harvey did not need the right value. The program makes four of his own sums too, in pounds and ounces, and they agree with the ones that he printed. It writes all numbers to `sims/F9/harvey/out/`.

*What it leaves out.* Each stroke is the same here. A real heart sends out more blood in a person who moves, and the values differ from person to person. The sum says that the blood must come back, and it does not show the way. It is a sum and no test of health.

*What to change.* In the folder `sims`, run `go run ./F9/harvey -stroke 3.7`. This is about one drachm, as in the first row of Harvey's table. The hour still gives 15.54 L, 3.1 times the blood of the body. Then run it with `-stroke 1`. Before you look, say if Harvey's argument still holds for one hour, and if it holds for one day.
:::

::: lab lab:f9-02-harveys-sum (Harvey's sum with your own pulse) {kind=home kit=kitchen hazard=0 minutes=25 days=1 replicates=5 people=self control="the same sum with Harvey's smallest stroke of one drachm, 3.7 mL"}
*Question.* How long does your heart need to send out your own mass in blood?

*Your prediction.* Write a time: a minute, an hour or a day.

::: safety
This is a sum and not a health test: no result here says that you are well or ill. Do not hold your breath, and do not tie anything round an arm.
:::

*You need.* A chair, a clock that shows seconds, paper, and a scale (or your mass from memory).

*Steps.*

1. Sit for five minutes and do nothing.
2. Put two fingers on the inside of your wrist, under the thumb, until you feel the beat.
3. Count the beats for 30 seconds and double the number. Do this five times, with half a minute between, and take the mean.
4. Multiply by 0.070 litres, and then by 60. This is the blood of one hour.
5. Multiply by 1.06 to get kilograms, and divide your mass by the result. This is the time in hours.

*From counts to an answer.* A person of 60 kg with 70 strokes gets 312 kg in an hour, and 60/312 of an hour is about 12 minutes. Now make the sum with Harvey's drachm of 3.7 mL. Does his conclusion change?

*What could be wrong.* You measured the pulse and not the stroke. In healthy adults the stroke goes from about 50 to about 140 mL [@kawelboehm2025]. So write your answer as a range.

*Cleaning.* None.
:::

What is still argued? How large a part the numbers had in Harvey's mind. He tells the sum as the start of his thinking. But he also calls the heart the sun of the body, and compares the blood to the rain of Aristotle, which rises and returns [@harvey1847].
