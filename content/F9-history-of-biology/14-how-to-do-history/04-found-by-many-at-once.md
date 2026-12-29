---
title: Found by many at once
---

In the last week of May 1970 Howard Temin of Madison in Wisconsin gave a talk in Houston. He and Satoshi Mizutani had found something that by the common view should not be there. Soon after he came home, the telephone rang. It was David Baltimore, of a university near Boston. He had the same result, and his paper had already gone to the journal *Nature* [@coffin2021].

The *question* behind both papers concerned a virus of chickens and one of mice that cause cancer. Their genes are RNA. How can such a virus change a cell for good? Temin had argued for years that the virus makes a DNA copy of itself. Most colleagues did not believe it, and with reason. As far as anybody had seen, the message goes from DNA to RNA, and his evidence was indirect. The new *evidence* was direct. Inside the particles of the virus sat an enzyme that builds DNA from an RNA pattern. An editor of *Nature* gave it the name reverse transcriptase.

*Who did it?* In Madison it was Mizutani, a young researcher in Temin's group, who looked for the enzyme in the particles. Baltimore could build on work with Alice Huang, who had found another enzyme packed inside another virus. *What came of it?* A tool that laboratories use every day, and a first target for medicines against viruses of this kind. The Nobel Prize of 1975 went to Temin, Baltimore and Renato Dulbecco. Mizutani was not among them.

This is told by John Coffin, a student in Temin's group in 1970, who wrote it down fifty years afterwards [@coffin2021]. @fig:f9-14-june-1970 has the days.

::: figure fig:f9-14-june-1970 {fig=f9-14-june-1970 width=1 alt="A time line to scale from 20 May to 30 June 1970. Bar, 22 to 29 May: Houston, Temin speaks. Bar, 4 to 9 June: Cold Spring Harbor, Baltimore speaks. Dot, 15 June: Temin's paper reaches the journal. Dot in colour, 27 June, 12 days later: both papers are printed."}
Two groups and five weeks, May to June 1970, after @coffin2021. A bar is a meeting of several days, and a dot is a day.
:::

*Nature* held Baltimore's paper back until the other one came on 15 June, and printed both side by side twelve days later. Who was first, then? By the talk, Temin. By the arrival of the paper, Baltimore. By the printed page, neither. "First" can mean three things, and each needs its own source.

## A list of 148

::: definition def:f9-14-multiple-discovery (Multiple discovery) {lean="none: a pattern in history"}
A **multiple discovery** is one result that two or more people reach without knowing of each other's work.
:::

In 1922 William Ogburn and Dorothy Thomas printed a list of 148 inventions and discoveries that were made more than once [@ogburn1922]. Number 131 is natural selection, with Darwin and Wallace, both in 1858. Number 132 is the laws of heredity, with Mendel in 1865 and De Vries, Correns and Tschermak in 1900.

The authors think that a discovery comes when the parts for it lie ready. In 1970 they did: pure virus, a test for enzymes that make DNA, and the example of an enzyme inside a virus particle.

But the list was made by looking for doubles. Results that only one person found are not in it, so it cannot tell how common doubles are. The entry on heredity shows a second trap. Mendel's paper had been in libraries for 34 years when it was found again. That is not a race, but a silence that ended.

## Who comes first?

Think of the simplest race. Several equal groups work on one question, and none knows of the others. How often is a given group the first?

::: proposition prop:f9-14-each-first-equally-often (Each is first equally often)
Let $n$ workers, $n \ge 1$, search at the same time. Their times are independent and have one common law, and ties have chance 0. Then each of them is first with chance $1/n$.
:::

::: proof
Let $T_1, \ldots, T_n$ be the times. They are independent and have the same law. So the list of times keeps its law when two workers change places. Exchange worker 1 with worker $k$. The event "worker 1 is first" turns into the event "worker $k$ is first", and its chance stays the same. All $n$ workers therefore have one common chance $p$ to be first.

With chance 1 there are no ties, so exactly one worker is first. The $n$ events exclude each other, and together they have chance 1. Hence $np = 1$, and $p = 1/n$.
:::

@fig:f9-14-three-workers shows the same thing for three workers by counting.

::: figure fig:f9-14-three-workers {fig=f9-14-three-workers width=0.9 alt="The six orders of the workers A, B and C: ABC, ACB, BAC, BCA, CAB, CBA. The first places stand in a frame. A is first in two rows, in colour."}
Three equal workers can finish in six orders, and all six are equally likely. A is first in two of the six, which is one third.
:::

The statement needs only that the workers are equal. That is also its limit. Real groups differ in money, in instruments and in the hours that somebody has free from other work. If you find that one kind of person is first far more rarely than $1/n$, then the assumption "equal" is wrong somewhere, and the interesting question is where.

## How long until the second?

Now take the simplest law for the times: in each year of work a group has the same small chance to find the answer, no matter how long it has searched. Let one group need 10 years in the mean. Five such groups together have five times the chance in each year, so the first result comes after $10/5 = 2$ years in the mean. From then on four groups go on searching, if nobody tells them, and the next result comes after $10/4 = 2.5$ more years in the mean.

This is the answer to the first question of the opening. When science travelled by ship, a gap of two and a half years was short enough for the second group to finish in good faith. With 20 equal groups the second result follows the first after $10/19$ of a year, about six months. The more people stand before a question, the more often two of them stand there together.

::: simulation sim:f9-14-priority (Five equal workers, one answer) {sim=priority}
The program `priority` lets five workers search for the same answer. They start on the same day and are equally good. Each one needs a random time, with a mean of 10 years, and has the same chance to find the answer in each year. All these numbers are made up. The program plays the search 10,000 times. Worker 1 is first 2,029 times, and the others are first 2,000, 1,982, 1,991 and 1,998 times. This is 1 run in 5 for each, as the proposition says. The first one has the answer after 2.0 years in the mean, and the second one 2.5 years later. In 33 runs of 100 the second one comes less than one year after the first. So in a single run there is a winner, and a book could praise this person as the best of the five. The program knows that the five are equal. It writes its tables to `sims/F9/priority/out/`.

*What it leaves out.* Real workers read the same papers, share tools and helpers, and have unequal money and time. The program knows one way to be first, to have the answer. In history a person can find something first and print it later, or print it where few people read it.

*What to change.* In the folder `sims`, run `go run ./F9/priority -fast 2`. Worker 1 is now twice as fast as each of the others. Before you look, guess how often worker 1 is first. The answer is 33.7 runs of 100, so in most runs somebody else wins. Then run it with `-workers 20` and see how close the second one comes.
:::

So a double is not a sign of theft. The sum cannot tell you what happened in a given case. For that you need letters and dates, as in Chapter 5.
