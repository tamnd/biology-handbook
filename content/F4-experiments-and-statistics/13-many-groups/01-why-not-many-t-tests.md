---
title: Why not many t tests
---

The t test of Chapter 11 compares two groups, and it works well for two. When you have four groups, the natural move is to run it on every pair. Four groups make six pairs: control against A, control against B, control against C, A against B, A against C, and B against C. Six small tests, each one you already know how to do. The plan looks thorough. It is the wrong plan, and the reason is worth seeing in full, because it is the reason the rest of the chapter exists.

Set a test at the usual level, so that when two groups are in truth alike it still calls a difference one time in twenty. That one in twenty is the false alarm rate of a single test: the chance of crying difference when there is none. For one test it is a chance you accept. The trouble starts when you run many tests and ask a new question of the whole set: what is the chance that at least one of them cries difference? Each test gets its own throw of the dice, and the throws pile up.

Work the chance the plain way. One test is quiet, that is, calls no difference, with chance nineteen in twenty, or $0.95$. If the tests are separate, two are both quiet with chance $0.95 \times 0.95$, three with $0.95$ multiplied by itself three times, and so on. The chance that at least one is not quiet is one minus the chance that all are quiet.

::: example ex:f4-13-six-tests (The chance of a false alarm across six tests)
Four groups that are in truth all alike give six pairs to test. Each test is quiet with chance $0.95$. All six are quiet with chance $0.95^6 = 0.74$. So the chance that at least one of the six cries difference is $1 - 0.74 = 0.26$, about one in four. You set out to accept a one in twenty risk and you walked into a one in four risk without noticing.
:::

This is the problem of **multiple comparisons**: when you run many tests on one set of data, the chance that at least one gives a false alarm grows with the number of tests, and it grows fast. @fig:f4-13-false-alarm draws the climb. With one test the chance is the five in a hundred you chose. By six tests it is near a quarter. By fourteen tests it is better than even, so a false alarm is more likely than not. The number of pairs grows faster than the number of groups, because each new group pairs with all the groups already there, so the climb only steepens as groups are added.

::: figure fig:f4-13-false-alarm {fig=f4-13-false-alarm width=0.9 alt="A rising curve on axes of the number of tests, from zero to twenty, against the chance of at least one false alarm, from zero to one. The curve starts low at one test, where the chance is the five in a hundred you chose, climbs through about a quarter at six tests, crosses a half near fourteen tests, and keeps rising toward one. Three points are marked: one test at five in a hundred, six tests at about a quarter, and fourteen tests a little past a half. A dotted line marks the half. The more tests you run on groups that are alike, the more likely a false alarm."}
The chance of at least one false alarm against the number of separate tests, each at the five in a hundred level. The chance is 0.05 for one test, 0.26 for six and 0.51 for fourteen. The dotted line marks one half.
:::

::: check chk:f4-13-count-pairs
You have five groups to compare. How many pairs of groups are there to test? Use the rule that $k$ groups make $k(k-1)/2$ pairs.
:::

::: example ex:f4-13-ten-groups (Ten groups, forty-five tests)
Ten groups make $10 \times 9 / 2 = 45$ pairs. If the ten are in truth alike, all forty-five tests are quiet with chance $0.95^{45} = 0.10$, so the chance of at least one false alarm is $1 - 0.10 = 0.90$. Nine times in ten you would report a difference that is not there. A plan that tests every pair of ten groups is a plan to find something whether or not anything is real.
:::

You could try to rescue the many-tests plan by making each test stricter, so that the pile of tests still carries only a one in twenty risk between them. That idea is sound, and it returns in @sec:after-a-significant-result as the correction you apply once you already know which pairs you care about. But as a first move it is wasteful: making every test stricter throws away the power to see a real difference, and it still answers six small questions when you only asked one. The one question is whether the groups differ at all. The next section builds a single test for that one question, and it rests on an idea you already hold from Chapter 7: the variance.
