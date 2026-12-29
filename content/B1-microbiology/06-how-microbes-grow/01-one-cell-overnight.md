---
title: One cell overnight
---

Put one cell of *Escherichia coli* under a microscope that is kept warm, on a thin layer of jelly with food in it. The cell is a short rod, about two thousandths of a millimetre long. It gets longer. A waist appears in the middle, the waist closes, and two rods lie end to end. Some twenty minutes later there are four, then eight. After a few hours the rods cover the picture, and you have to give up counting.

For a plant or an animal, "to grow" means to get larger. A microbiologist uses the word in two senses. The single cell grows to about twice its size and divides. The *culture*, the whole lot of cells in the flask, grows in number. When this chapter speaks of growth, it means the second.

## What is in the broth

A cell that makes a second cell has to build everything twice. It needs carbon, nitrogen, phosphorus, sulfur and some metals, it needs energy, and it needs water. Chapter 5, How microbes feed, tells how different those needs are. Whatever they are, the person who grows a microbe has to supply them.

::: definition def:b1-06-growth-medium (Growth medium) {lean="none: a term of the laboratory"}
A **growth medium** is a mixture of water and other substances that holds all that a certain microbe needs for growth, in a form that it can take in.
:::

There are two ways to make one. In a *defined medium* each substance and its amount are known: so much of one sugar, so much of each salt. In a *rich medium* a part comes from living things, such as an extract of yeast or of meat. It holds ready building blocks, and nobody knows its full list. Cells grow faster in a rich medium, since they need not make each building block from sugar. The defined medium is the better tool for a question, because you can change one substance and leave the rest as it was.

A medium for one microbe is no medium for another. Some need light, some need hydrogen gas, and some need another living species. For most species in soil and sea, nobody has yet found a medium at all. Chapter 7, Counting microbes, comes back to that.

## Two, four, eight

Take a culture in which each cell divides once in a fixed time. That time is the [[doubling-time>]]: the time in which the number becomes twice as large. After one doubling time there are 2 cells for each cell at the start, after two there are 4, after three 8. After $n$ doublings there are $2^n$.

::: example ex:b1-06-one-to-a-billion (From one cell to a billion)
*E. coli* in a rich medium at \qty{37}{°C} doubles in about 20 minutes [@milo2015]. When does one cell have a billion descendants?

*How many doublings?* Ten doublings give $2^{10} = 1024$, which is about a thousand. A billion is a thousand times a thousand times a thousand. So it takes about three times ten doublings, and $2^{30} = 1073741824$.

*How long?* $30 \times 20 = 600$ minutes, and that is 10 hours. One cell at nine in the evening could be a billion at seven in the morning.

*Look at the last hour.* At six o'clock there were three doublings fewer: $2^{27} = 134217728$, about 134 million. So seven eighths of all the cells came in the last hour.
:::

Volume F1 follows this sum for two days and arrives at a ball of bacteria heavier than the Earth. The sum is right, and the ball never comes, so one of its assumptions must fail. The next two sections show where.

## A line you can read

Cells that double do not give a handy curve. Draw the number against time on a plain axis, and for most of the night the curve lies flat on the floor. Then it shoots off the page. You cannot see from it whether the doubling time was the same at midnight as at six.

There is a better way to draw it. Let each step up the axis stand for a doubling, so that 1, 2, 4, 8 and 16 lie at equal distances. Then a culture with a constant doubling time climbs one step in each doubling time, and its points lie on a straight line. @fig:b1-06-doubling-line shows both ways.

::: figure fig:b1-06-doubling-line {fig=b1-06-doubling-line width=1 alt="Two charts of the same made-up culture, which starts with one cell and doubles every 20 minutes for two hours. Panel a, a plain axis from 0 to 64 cells: the points 1, 2, 4, 8, 16, 32 and 64 lie on a curve that is almost flat at first and then steep. Panel b, an axis on which each step is a doubling: the same seven points lie on a straight line. A small staircase under the line shows one step to the right, 20 minutes, and one step up, twice as many."}
One culture drawn in two ways, with made-up numbers: one cell that doubles every 20 minutes. On the right each step of the upright axis is a doubling, and the points lie on a line.
:::

A line with a steeper slope means a shorter doubling time. A bend means that the speed has changed. That is why each growth curve in a paper is drawn on such an axis.

Most tables and most computers use the *natural logarithm*, written $\ln$. It turns "times two" into "plus $\ln 2$", and $\ln 2$ is about 0.693. Let $N$ be the number of cells at the time $t$, let $N_0$ be the number at the start, and let $T_\mathrm{d}$ be the doubling time. The number of doublings up to the time $t$ is $t/T_\mathrm{d}$.

::: proposition prop:b1-06-doubling-line (The doubling line)
Let a culture grow as $N = N_0 \cdot 2^{t/T_\mathrm{d}}$, with a first number $N_0 > 0$ and a constant doubling time $T_\mathrm{d} > 0$. Then
$$ \ln N = \ln N_0 + \frac{\ln 2}{T_\mathrm{d}}\, t. $$
So the natural logarithm of the number is a straight line against time, and its slope is $\ln 2$ divided by the doubling time.
:::

::: proof
The number $N_0$ and the power $2^{t/T_\mathrm{d}}$ are both above 0, so $\ln N$ exists for each time. The logarithm of a product is the sum of the logarithms, so $\ln N = \ln N_0 + \ln\bigl(2^{t/T_\mathrm{d}}\bigr)$. The logarithm of a power is the exponent times the logarithm of the base, so the last term is $(t/T_\mathrm{d}) \ln 2$. The first term does not contain $t$. The second is $t$ times the constant $\ln 2/T_\mathrm{d}$. That is the equation of a straight line with this slope.
:::

The slope has a name of its own. It is the *specific growth rate* $\mu$, and it tells by which part of itself the culture grows in a unit of time:
$$ \mu = \frac{\ln 2}{T_\mathrm{d}}. $$
A doubling time of 20 minutes gives $\mu = 0.693/20 = 0.035$ for each minute, or 2.1 for each hour. A large $\mu$ means fast growth, and a long doubling time means slow growth.

The proposition is about numbers that double. It is not about a flask. It says: *if* the doubling time is constant, *then* the line is straight. Whether the cells keep to it is a question for the next section, and only readings can answer it.

So two readings are enough for a doubling time. From 3,000 cells to 192,000 in three hours is a factor of 64, or six doublings, and each took 30 minutes. But two readings always give a line, for a line goes through any two points. They cannot tell you whether growth was steady between them. For that you need a third reading, and better ten.

::: check chk:b1-06-seven-eighths
One cell becomes a billion in 30 doublings. At which doubling does it pass half a billion? What would you see of the culture two hours before the end?
:::

::: check chk:b1-06-which-is-steeper
Two cultures are drawn on the axis of @fig:b1-06-doubling-line, panel b. Both are straight lines. Culture A starts higher, and culture B is steeper. Which one doubles faster? Will B pass A?
:::

::: check chk:b1-06-which-medium
You want to know whether a strain can live on milk sugar as its only source of carbon. Do you take a rich medium or a defined one? Why?
:::
