---
title: Killing goes by tenths
---

Strawberry nectar is pink, sweet and sour. A group in northern Italy wanted to know how much heat it takes to make it safe to keep. So they put a harmless strain of *Escherichia coli* into it on purpose, about 30 million living cells for each millilitre, and warmed it to \qty{65}{°C} while it was stirred. Then they took samples and counted colonies [@pavonvargas2025; @pavonvargasdata2024].

After one minute about 103,000 living cells were left in a millilitre. After two minutes there were about 2,600.

In the first minute nearly 30 million cells died. In the second, only 100,000 died. The heat was the same. Were the last cells tougher than the first?

## The same share, not the same number

That is not needed to explain the numbers. Think about one cell. At each moment some water molecules hit its proteins so hard that one of them loses its shape. If it is a protein that the cell cannot do without, the cell is dead. When that happens is a matter of chance. So in each second, each living cell has a certain chance to die.

Now take many cells. If the chance is one in ten, then of 1,000 cells about 100 die in this second. Of the 900 that are left, about 90 die in the next. The number that die falls because fewer are there to die. The *share* that dies stays the same.

You know this from Volume F2, where a half-life is the time in which half of something is gone. It fits here too, but halves are small steps on the way from millions to none. So people count in tenths.

::: definition def:b1-08-decimal-reduction-time (Decimal reduction time) {lean="none: a term for a measured time"}
The **decimal reduction time** $D$ of a kind of cell is the time after which one tenth of the living cells is left, under stated conditions. The conditions are the liquid, its acidity and the strength of what kills, such as the temperature.
:::

One decimal reduction time leaves a tenth. The next leaves a tenth of that tenth. @fig:b1-08-tenths-strip shows it with 1,000 cells.

::: figure fig:b1-08-tenths-strip {fig=b1-08-tenths-strip width=1 alt="Four square panels in a row with dots for living cells. (a) at the start 1,000 dots, a dense field; (b) after one D 100 dots; (c) after two D 10 dots; (d) after three D one dot."}
Each decimal reduction time $D$ leaves one tenth. (a) 1,000 living cells. (b) 100. (c) 10. (d) 1. The dead cells are left out. The positions of the dots are random. This is a drawing of the rule and not a measurement.
:::

What comes after the last panel? One more $D$ leaves a tenth of a cell. There is no such thing. But suppose that you had ten flasks like this one. Then about one of the ten would hold a living cell. So below one cell the number becomes a *chance*, and the whole safety of tinned food rests on it.

::: proposition prop:b1-08-tenths-survive (After n decimal reduction times)
Suppose that each living cell has the same chance to die in each unit of time, whatever happened before. Let $D > 0$ be the time after which the share $1/10$ is expected to be alive. Then the share that is expected to be alive after the time $nD$ is $10^{-n}$, for each whole number $n \ge 0$.
:::

::: proof
At the time 0 all cells are alive, so the share is $1 = 10^{0}$. Suppose that the share after $nD$ is $10^{-n}$. A cell that is alive at this moment has the same future as a cell at the start, because its chance does not depend on what happened before. So a tenth of the living cells is expected to be alive after one more $D$. The share is then $10^{-n} \times 1/10 = 10^{-(n+1)}$. Step by step this gives every whole number $n$.
:::

The proof is about the model. Whether real cells follow the model is a question for the plate with the colonies.

In one $D$ the number is halved a little more than three times, since $2^{3.32} = 10$. So $D$ is 3.32 half-lives.

## A straight line on a log scale

If each step of time takes the same share, each step takes the same amount off the *logarithm*. One tenth is one step down. So on a scale with 1, 10, 100, 1,000 at equal distances, the points should lie on a straight line. It is the line of growth from Chapter 6, How microbes grow, turned upside down.

@fig:b1-08-survival shows the strawberry nectar at three temperatures. Each point is the mean of the logarithms of two samples.

::: figure fig:b1-08-survival {fig=b1-08-survival width=1 alt="A plot of living cells in a millilitre on a log scale against the time from 0 to 2 minutes. All three lines start near 30 million. Round points for 60 degrees fall to 3.1 million at one minute and 200,000 at two. Squares for 65 degrees fall to 103,000 and 2,600. Triangles for 70 degrees fall to 1,800 at half a minute and 10 at one minute."}
Living *E. coli* in strawberry nectar at three temperatures. Points: means of two samples, from the open data [@pavonvargasdata2024]. Lines: the straight line that fits best. At \qty{70}{°C} no colony was found after two minutes, which means fewer than about 10 in a millilitre.
:::

::: evidence ev:b1-08-nectar (A fixed number, a fixed share, or one moment for all?)
*Question.* How does the number of living cells fall with time at a steady temperature?

*Method.* The cells went into a stirred vessel with warm nectar. When the nectar had the right temperature the clock was started, and samples were taken after 0, 0.5, 1 and 2 minutes. Each was thinned and spread on plates, and the colonies were counted [@pavonvargas2025].

*Prediction.* If heat kills a fixed *number* in each minute, then after a first minute with 30 million dead, nothing is left for the second. If all cells are alike and die at one *moment*, the count stays at 30 million and then drops to nothing. If heat kills a fixed *share*, the logarithm falls on a straight line.

*Control.* The count at the time 0 comes from the same vessel. The whole trial was done again in a plain salt solution of the same acidity.

*Result.* At 60 °C the points lie within about 0.1 of a straight line on the scale of logarithms. The line falls by 1.12 in each minute. At 65 °C it falls by 1.98.

*Rules out.* A fixed number, and one moment for all. In the second minute at 65 °C cells were still dying, and some were still alive.

*Open.* Four times and two samples are few. At 65 °C the points sag below the line by 0.2 in the middle, so the death was faster at first than later. The heating up took some time, and what died then is not in the picture.
:::

::: example ex:b1-08-read-d (Read D from the line)
At \qty{65}{°C} the line falls by 1.98 tenfold steps in a minute. One step takes $1/1.98 = 0.51$ minutes, so $D$ in this nectar is about half a minute. At \qty{60}{°C} it is $1/1.12 = 0.89$ minutes, and at \qty{70}{°C} $1/6.48 = 0.15$ minutes, or 9 seconds.

*Use it.* You begin with $3 \times 10^{7}$ living cells in a millilitre. How long at \qty{65}{°C} until one is left in a litre? A litre holds 1,000 millilitres, so the start is $3 \times 10^{10}$ cells. The logarithm of this number is 10.5. So you need 10.5 steps, or $10.5 \times 0.51 = 5.4$ minutes, if the line stays straight for so long.
:::

Ten degrees more, from 60 to 70, made $D$ six times shorter. @sec:why-boiling-is-not-enough puts this to use.

::: pitfall pit:b1-08-two-logarithms (Two kinds of logarithm)
Some books write the law of killing with powers of $e$, as $N = N_0 e^{-kt}$. Then $D = 2.303/k$, because $\ln 10 = 2.303$. If you read the slope from a plot of *common* logarithms, the factor 2.303 is in it already, and $D$ is one divided by the slope. Mix the two, and your $D$ is 2.3 times too long. This happens in print: the paper on the nectar lists a $D$ of 1.17 minutes at \qty{65}{°C}, and its own counts give about half a minute.
:::

## Twelve tenths for a tin

In 1922 J. R. Esty and K. F. Meyer in San Francisco published how spores of the bacterium that causes botulism stand heat [@esty1922]. People had died from tinned food. From work of this kind grew an agreement for tins of food that is not sour: heat them for at least twelve decimal reduction times of those spores. It is known as the *12-D* rule.

Why so many? Follow the numbers.

::: example ex:b1-08-twelve-tenths (Twelve decimal reductions, with made-up numbers)
A made-up spore has a $D$ of \qty{1}{min} in a certain food at a certain temperature. Each tin of a factory holds 1,000 such spores, which is far more than usual.

*After 3 minutes* the share $10^{-3}$ is left. With 1,000 spores at the start, about one is alive in each tin. All the tins are at risk.

*After 6 minutes* the share is $10^{-6}$. One tin in a thousand holds a living spore.

*After 12 minutes* the share is $10^{-12}$. That makes $1000 \times 10^{-12} = 10^{-9}$ spores for a tin: one tin in a thousand million.

The first three minutes and the last three minutes kill the same share. In the last three no plate in the world would show you a difference. You know it from the line only.
:::

The number twelve is a margin that people chose, and no law of nature. To see all twelve steps in one flask you would need more than $10^{12}$ spores. So the rule stretches a line far beyond its last point. For heat this has held up well for a century of tins.

## Where the line bends

In 1907 Thorvald Madsen and Max Nyman, and in 1908 Harriette Chick, found on their own that the logarithm of the living spores falls in a straight line when a chemical acts on them [@madsen1907; @chick1908; @scharff1912]. Chick also tried growing cells. There the line often bent. Death was fast at first and slower later.

Why? The proposition tells you where to look. It assumes that each cell has the *same* chance. If a few cells are tougher, they are the last ones left, and the line flattens out into a tail. Cells can also sit in clumps, or behind a crumb, or in a film on a wall ([[biofilm|biofilms]], Chapter 6). So a tail tells you that the cells were not all alike, or not all in the same place.

## Lab: a hundred cells of paper

::: lab lab:b1-08-paper-cells (Killing by chance) {kind=home kit=kitchen hazard=0 minutes=40 replicates=5 people=none control="the same throws without taking any square away: about half of the hundred show a cross each time"}
*Question.* Do things that die by chance fall by the same share in each step? And what does a small group of tough ones do to the line?

*Your prediction.* You throw 100 squares, and each has a cross on one side. After each throw you take away all that show the cross. After how many throws are ten left? After how many is none left?

::: safety
Nothing here can hurt you but the scissors. Keep small pieces away from small children.
:::

*You need.* Stiff paper, scissors, a pen, a cup and squared paper.

*Steps.*

1. Cut 100 squares, about \qty{1}{cm} wide. Draw a cross on one side of each. These are the living cells.
2. *The control.* Shake them in the cup and throw them on the table. Count the crosses. Put all back and do it five times. The mean should be near 50.
3. Now the killing. Throw, take away each square that shows a cross, and count what is left. Throw the rest again. Go on until none is left.
4. Do step 3 five times, each time with all 100.
5. *The tough ones.* Mark ten squares with a line in colour. For this round a marked square dies only when it shows its cross in *two* throws in a row. Do it five times.

*From counts to an answer.* For each throw take the mean of the five runs. Plot it on a scale with 1, 10 and 100 at equal distances. Draw the line. How many throws take you from 100 to 10? The model says 3.3. That is the $D$ of your paper cells, in throws.

*What could be wrong.* Thick ink can make a square fall more often on one side; your control shows it. Below ten squares the runs differ much from each other. That is chance and no mistake, and it is the reason for five runs. Then compare the last throws of step 3 and step 5. In which plot can you see the tail?
:::

::: simulation sim:b1-08-heatkill (A thousand flasks, cell after cell) {sim=heatkill}
The program `heatkill` follows 1,000 flasks with 1,000 living spores each. The spores belong to a harmless spore former that is made up. Each one dies by one hit, and at each moment each living spore has the same chance of a hit. You type the decimal reduction time $D$ yourself. The default, 2 minutes, is a made-up number that belongs to no real food or tool. Of the million spores, 99,776 are alive after one $D$, 9,916 after two and 938 after three. The law says 100,000, then 10,000, then 1,000. After three $D$ the first flask has no living spore, but 608 of the 1,000 flasks still have at least one. After five $D$ there are 11 such flasks. The results are in `sims/B1/heatkill/out/`.

*What it leaves out.* The heat is there at once and is the same in each corner. No spore needs two hits, none recovers, and none hides in a clump. So the program shows a law of chance, and it is no advice for a kitchen.

*What to change.* In the folder `sims`, run `go run ./B1/heatkill -tough 0.01`. One spore in 100 now has a $D$ that is five times as long. After five $D$, 1,000 spores are alive and not 11. Draw both runs on a log scale and find the tail. Then run it with `-cells 10`, a cleaner start, and compare the flasks after three $D$.
:::

::: check chk:b1-08-second-minute
Go back to your first prediction. Which rule of killing would leave none after the second minute, and which rule would leave about 300?
:::

::: check chk:b1-08-how-many-d
A liquid has a million living cells in a millilitre. After some time it has 100. How many decimal reduction times have passed? How many half-lives?
:::
