---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so. All problems are done on paper or with dry things. None asks you to grow a microbe.

::: exercise exr:b1-07-four-squares {level=1 kind=computation}
In a chamber \qty{0.1}{mm} high you count 72 yeast cells in four squares of \qty{0.2}{mm} side together (made-up numbers).

1. How many cells are in a millilitre?
2. How large is the standard deviation of the count, in cells and in percent?
:::

::: exercise exr:b1-07-pick-the-way {level=1 kind=context}
Pick the best way of counting for each question, and give one reason.

1. How fast does a pure culture of yeast grow during one afternoon?
2. How many cells, dead or living, float in a lake?
3. Does a yoghurt keep the number of CFU that its label promises?
4. Which kinds of bacteria live in a hot spring, when nobody can grow them?
:::

::: exercise exr:b1-07-row-of-tubes {level=1 kind=computation}
A sample has 3,000,000 CFU in a millilitre (a made-up number). You make the tubes $10^{-1}$ to $10^{-5}$ and put \qty{0.1}{mL} of each on a plate. Draw the row, and write under each plate how many colonies you expect. Which plates can you count?
:::

::: exercise exr:b1-07-two-tubes-six-plates {level=2 kind=data}
Six plates got \qty{0.1}{mL} each (made-up numbers).

| Tube | Plate 1 | Plate 2 | Plate 3 |
| --- | --- | --- | --- |
| $10^{-4}$ | 212 | 187 | 201 |
| $10^{-5}$ | 24 | 17 | 15 |

1. Work out the CFU in a millilitre from the three plates of each tube.
2. How many millilitres of the undiluted sample lie on all six plates together? Use this to make one number from all colonies.
3. Give the number with its standard deviation. How many digits do you print?
4. Why is this better than the mean of the two results in part 1?
:::

::: exercise exr:b1-07-two-plates-differ {level=2 kind=derivation}
Two plates come from the same tube, and each count has the variance $m$, its mean.

1. Variances of independent things add, also for a difference. Show that the difference of the two counts has the standard deviation $\sqrt{2m}$.
2. The sum of the two counts is a good stand-in for $2m$. Test two pairs: 100 and 125, and 100 and 160. How many standard deviations apart are they?
3. For which pair would you look for a cause?
:::

::: exercise exr:b1-07-wells-without-growth {level=2 kind=estimation}
A direct count shows how to thin lake water until a well gets 2 cells on average. You fill 96 wells with it. After four weeks 83 wells show no growth. The numbers are made up.

1. What is the mean number of *growing* cells in a well?
2. Which share of the cells could grow here?
3. A friend says: 13 wells of 96 have growth, so 13.5 percent of the cells can grow. Where is the mistake?
:::

::: exercise exr:b1-07-razumovs-sewage {level=2 kind=data}
Pairs of Razumov's, in bacteria for each cubic centimetre [@razumov1932].

| Water | Microscope | Plate |
| --- | --- | --- |
| sewage that enters a filter bed | 288,000,000 | 1,800,000 |
| the same sewage as it leaves the bed | 140,000,000 | 280,000 |
| Lake Mauzly, near the north shore | 236,000 | 310 |
| Lake Urgun | 1,577,000 | 76 |

1. How many cells were there for each colony in each water?
2. By what factor did the filter bed lower each of the two counts?
3. Someone plans to praise the filter bed in the newspaper. Which count will they use? What would you write?
4. Suggest a reason why the plate count fell more than the direct count.
:::

::: exercise exr:b1-07-from-reads-to-cells {level=2 kind=computation}
A sample has 2,000,000 copies of the 16S gene in a millilitre. The reads are 56 percent of kind A (7 copies in each cell), 24 percent of kind B (2 copies) and 20 percent of kind C (1 copy). The numbers are made up.

1. How many cells of each kind are in a millilitre?
2. What are the shares of the cells?
3. Which kind led by reads, and which leads by cells?
:::

::: exercise exr:b1-07-best-window {level=3 kind=derivation}
A plate with $N$ colonies has an error by chance of $100/\sqrt{N}$ percent. Say that it also loses colonies that hide behind others, $N/38$ percent of them, as in the model of @fig:b1-07-luck.

1. Make a table of both errors for $N = 30$, 100, 200, 300 and 600.
2. Take the square root of the sum of the squares as the total error. For which $N$ is it smallest? Use calculus or try values.
3. Colonies of another kind are twice as wide, so that the loss is four times as large. Where does the best number go?
4. What does your result say about "30 to 300" as a rule for all microbes?
:::

::: exercise exr:b1-07-rest-or-hunger {level=3 kind=context}
In a lake one cell in 5,000 forms a colony on the usual plate. Two ideas: (a) most of the others are dead, (b) most of the others live and do not like the plate. Plan on paper a study that a lake laboratory could do to tell them apart.

1. Name at least two measurements from this chapter, and say what each idea predicts for each.
2. Which controls do you need?
3. Which result would show that both ideas are partly right?
:::

::: exercise exr:b1-07-two-yoghurts {level=3 kind=context}
"Our yoghurt has ten times as many living cultures as brand B," says an advertisement. Its small print gives 500,000,000 cells in a gram, by flow cytometer, on the day of filling. For brand B it gives 50,000,000 CFU in a gram, on plates, at the end of the shelf life. The numbers are made up.

1. List all the differences between the two counts.
2. Which way does each one push the comparison?
3. Write the test that would settle the question fairly, with the number of pots and plates.
:::

::: exercise exr:b1-07-lentils-in-rice {level=3 kind=estimation}
A project with dry food. Mix a small spoon of dark lentils into a kilogram of white rice, and mix well. Take 30 level spoons one after the other, count the lentils in each, and put each spoon back and mix again before the next.

1. Work out the mean and the variance of the 30 counts. How near are they to each other?
2. Glue some of the lentils in lumps of five with flour paste, and let them dry. Do the 30 spoons again. What happens to the mean and to the variance?
3. Which case is a culture of single cells, and which one of chains?

Keep the rice with glued lentils away from the kitchen and put it on the compost afterwards.
:::
