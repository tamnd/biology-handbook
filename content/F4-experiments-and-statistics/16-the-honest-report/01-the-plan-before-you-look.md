---
title: The plan before you look
---

Two teams test the same drug on the same kind of mice. The first team writes, before the mice arrive, that it will compare resting heart rate between a treated group and a control group of forty mice each, with one two-sample test, at a line of 1 in 20. It runs that test, and it reports what the test gives. The second team collects the data, then looks. It tries heart rate, then blood pressure, then weight. It splits the mice by sex and tries again. It drops two animals that look odd. Somewhere in all that trying, one test comes out below the line, and the second team reports that one. Both teams end with a significant result. Only the first team's result means what a significant result is supposed to mean.

The difference is the plan. The first team fixed three things before it saw the data: the question it would ask, the test it would run, and how many units it would measure. Once those are fixed, the test has one chance to pass or fail, and the 1 in 20 false-alarm rate of Chapter 10 holds. The second team left all three open and settled them while looking at the data. Each thing left open is a fresh chance for noise to cross the line, and the false-alarm rate climbs far above the 1 in 20 the line promised. The number the second team reports as a p value no longer counts the thing a p value counts. @fig:f4-16-plan-first sets the two rates side by side.

::: figure fig:f4-16-plan-first {fig=f4-16-plan-first width=0.9 alt="Two bars on an axis from nought to 0.6 show the chance of a false alarm when the treatment does nothing. The left bar, headed one planned test, rises to one in twenty, the level the team chose, and is marked this is the rate the line promises. The right bar, headed twenty tests tried until one passes, rises far higher, to about thirteen in twenty, and is marked the rate once the choices are left open. A dotted line across both bars marks the one in twenty level. A note reads a plan fixes the question, the test and the sample size before the data arrive, so the false-alarm rate stays at the line you drew."}
The false-alarm rate, when the treatment does nothing, for one planned test and for a flexible analysis that tries twenty independent tests and reports the first to pass. The planned test holds the rate at the 1 in 20 you chose. Each of the twenty tests stays quiet with a chance of 0.95, so the chance that at least one crosses the line is 1 minus 0.95 to the power 20, which is about 0.64, or 13 in 20.
:::

The cure is to write the plan down and fix it in a form you cannot quietly change, before the data arrive. When that plan is recorded in a public place with a date stamp, the habit has a name. **Preregistration** is the act of recording the question, the test, the sample size and the line for significance in a public registry before you collect the data, so that the plan is dated and cannot be revised to fit the result. The registry keeps the plan where anyone can read it, so a reader can set what you planned against what you reported and see whether the two agree.

A plan does not stop you from doing anything. It sorts the work into two bins and keeps them apart. The planned test is the one you named in advance, and its p value means what Chapter 10 says it means. Everything else you try afterwards is exploration: honest, useful, and the source of the next study's plan, but not a test that carries a false-alarm rate. The fault is not in trying many things. The fault is in reporting one tried thing as if it had been the plan. Preregistration keeps you honest by freezing the plan where you and the reader can both see it.

::: example ex:f4-16-degrees-of-freedom (Why the choices add up)
Simmons and colleagues used a computer simulation to show how easy a false result is to reach without any lie [@simmons2011]. Give a worker four freedoms that look harmless: two outcomes to choose between, the choice to add ten more people to each group or not, the choice to drop one of three conditions, the choice to control for sex or not. Each freedom is a fork, and a worker who wants an effect can take, at each fork, the branch that helps. With the four freedoms together, the chance of a significant result when nothing is there rises from 1 in 20 to about 3 in 5. No single step looks dishonest. The harm comes from choosing each step after seeing where it leads, which a plan fixed in advance forbids.
:::

The sample size belongs in the plan for its own reason, and Chapter 15 gives it. A study too small to catch a real effect is likely to miss it, so a result that comes out not significant tells you little. Fixing the number of units in advance, from the effect you care about and the power you want, stops a worse habit as well: collecting data, peeking, and stopping the moment the p value dips below the line. That habit, which the next section meets again, turns the line into a target you creep up on rather than a test you pass or fail once.

::: check chk:f4-16-what-the-plan-fixes
A friend is about to start an experiment and asks what to write down before collecting any data. Name the three things the plan should fix, and say in one sentence what fixing each one protects.
:::

::: check chk:f4-16-explore-or-test
A team preregisters one test of a drug on heart rate, runs it, and reports a p value. While looking at the data it also notices that the drug seems to act only in the older mice, and it says so. Which of the two findings carries the false-alarm rate the p value promises, and how should the team describe the other one?
:::
