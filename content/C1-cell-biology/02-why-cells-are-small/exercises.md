---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell?

::: exercise exr:friend-and-elephant {level=1 kind=context}
A friend says: "The elephant must have huge cells. Look at it!" Answer in three sentences. Say what is the case, name the evidence for it, and name one kind of cell where your friend is a little bit right.
:::

::: exercise exr:two-balls {level=1 kind=computation}
One round cell is \qty{10}{\micro m} wide and another is \qty{100}{\micro m} wide. Calculate the surface, the volume and the surface-to-volume ratio of each. Which of the three numbers would worry the large cell?
:::

::: exercise exr:small-molecule {level=1 kind=computation}
A small molecule has $D = \qty{1000}{\micro m^2/s}$ in water. Use $t = L^2/(2D)$.

1. How long does it need to cross a cell that is \qty{10}{\micro m} wide?
2. How long does it need for \qty{1}{cm} of still water?
3. You put sugar in a cup of tea and do not stir. What do your numbers say about the spoon?
:::

::: exercise exr:two-jellies {level=1 kind=data}
@fig:exr-two-jellies shows the depth of the same dye in two jellies, A and B. The numbers are made up for this problem.

1. Read the square of the depth at 8 hours for each jelly. How far has the colour come in each?
2. The slope of each line is $2D$. Find both values of $D$ in mm² per hour.
3. Which jelly was made with more gelatine? Say why you think so.
4. After 20 hours the line of A bends and becomes flat. Name one reason that has to do with the bowl, and not with the walk.
:::

::: figure fig:exr-two-jellies {fig=c1-02-exr-two-jellies width=0.65 alt="A graph with time from 0 to 10 hours across and the square of the depth from 0 to 20 square millimetres up. Two straight lines start at zero. Line A passes through 16 at 8 hours. Line B passes through 4 at 8 hours."}
The square of the depth of a dye against time, in the jellies of @exr:two-jellies.
:::

::: exercise exr:tracks-lost {level=1 kind=context}
A drug takes apart the tracks on which the motors of a nerve cell walk. It does not touch diffusion, and it reaches all nerve cells of the body. Which nerve cells suffer first: those of the brain with short arms, those that end in the hand, or those that end in the foot? Which part of the cell suffers first? Give your reason.
:::

::: exercise exr:giant-in-the-news {level=1 kind=context}
A headline about *Thiomargarita magnifica* says: "Giant bacterium breaks the laws of physics." Read @org:t-magnifica again. Which part of the headline is wrong? Write a better headline of at most ten words.
:::

::: exercise exr:swollen-red-cell {level=2 kind=computation}
You put a human red blood cell into water with little salt. Water enters the cell. The membrane bends, but it hardly stretches, so its surface stays at \qty{149}{\micro m^2}.

1. Which shape does the cell have when it holds as much as it can?
2. Calculate the radius and the volume of that shape. By what factor has the volume of \qty{99}{\micro m^3} grown?
3. What happens when still more water enters? And what would happen earlier in a cell of the girl in @case:round-red-cells?
:::

::: exercise exr:food-to-spare {level=2 kind=derivation}
Let $R$ be the largest radius of @thm:largest-fed-cell. Show that a round cell with the radius $r$ is offered $(R/r)^2$ times as much food as it needs. Then use the result for the cancer cell of @ex:oxygen-limit.
:::

::: exercise exr:long-rod {level=2 kind=derivation}
A rod has the radius $r$ and the length $L$, and $L$ is much larger than $r$. Leave out its two ends.

1. Show that its surface-to-volume ratio is $2/r$.
2. Many bacteria are rods that grow longer and not thicker. What happens to the ratio while they grow?
3. A ball and a long rod have the same radius. Which has more skin for its volume?
:::

::: exercise exr:cold-jelly {level=2 kind=context}
"Is diffusion slower in the cold?" Plan the experiment with the jelly of @lab:dye-in-gel. Say what you change, what you keep the same, how many cubes and bowls you need, and what your control is. Say also what you would see if the answer is yes, and what if the answer is no.
:::

::: exercise exr:two-onions {level=2 kind=context}
A class measures 100 skin cells of one large onion and 100 of one small onion. The means are 330 and \qty{290}{\micro m}, and each has a standard error of \qty{5}{\micro m}. The class writes: "We have shown that large onions have larger cells." Does this follow? Find two faults, and say how to repair the study with the same number of measured cells.
:::

::: exercise exr:which-control {level=2 kind=data}
Here are invented results for the yeast of @ev:large-yeast. Each number is the share of cells that divide within three hours after they are cooled.

| Group | Time without division | Size | Share that divides |
| --- | --- | --- | --- |
| A | none | normal | 95 percent |
| B | 6 hours | large | 30 percent |
| C | 6 hours | kept small | 90 percent |

1. Which two groups must you compare to test the effect of size? Which two test the effect of the waiting time?
2. What do you conclude?
3. Suppose that C had been 30 percent. What would you conclude then?
:::

::: exercise exr:count-an-elephant {level=2 kind=estimation}
A person of \qty{70}{kg} has about 36 trillion cells.

1. How many cells does an elephant of \qty{4800}{kg} have? Say which idea of this chapter you use, and one reason why the answer is rough.
2. Suppose that the elephant grows for 25 years. How many new cells must it add in each second, on average? This is only the gain. It must also replace the cells that die.
:::

::: exercise exr:half-blue {level=2 kind=computation}
In the simulated result of @lab:dye-in-gel the blue rim is \qty{2.8}{mm} deep after 4 hours, in cubes of all sizes. For which edge $a$ is exactly half of the volume blue? Check your answer against the shares of the cubes of 2 and 3 centimetres.
:::

::: exercise exr:the-late-ones {level=3 kind=computation sim=crossing}
A cell must often wait for the slowest molecules and not for the mean. Run the simulation, and find the time after which 95 of 100 molecules have gone from the centre of a ball to its surface. Divide it by the mean time. Does this number depend on the size of the ball? How long does the cell of \qty{5}{\micro m} radius wait for 95 of 100 proteins with $D = \qty{10}{\micro m^2/s}$?
:::

::: exercise exr:when-to-stir {level=3 kind=derivation}
A stream carries a molecule over the length $L$ with the speed $v$. Diffusion would carry it there in the time $L^2/(2D)$.

1. Find the length at which the two times are equal.
2. A stream has the speed \qty{5}{\micro m/s}. Calculate this length for oxygen, for a protein, and for a small bag of cargo with $D = \qty{0.01}{\micro m^2/s}$.
3. An ordinary cell is \qty{20}{\micro m} wide. For which of the three is it useful to have motors in such a cell?
:::

::: exercise exr:who-escapes {level=3 kind=data}
Open the data set `cell-sizes`.

1. For each cell that the table calls a ball, calculate how long a protein with $D = \qty{10}{\micro m^2/s}$ needs from the centre to the surface.
2. Draw the time against the radius, with powers of ten on both axes. Which slope do you expect, and which do you find? Why is this not a test of the law of diffusion?
3. The ball of *Thiomargarita namibiensis* is almost as large as a frog egg, and it is not an egg. How long would a protein need from its centre? The note in the table says what fills the middle of this cell. Use that to say why the number does not matter.
:::

::: exercise exr:genes-or-skin {level=3 kind=context}
In @ev:large-yeast large cells were in trouble. Two ideas could explain it. In the first, one set of genes cannot serve so much cytoplasm. In the second, there is too little skin for the volume. Plan an experiment that can tell the two apart. Say what each idea predicts, which cells you compare, and which result would make you give up each idea.
:::
