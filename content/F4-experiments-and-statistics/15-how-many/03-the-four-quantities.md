---
title: The four quantities
---

Power, you have seen, moves with the effect size, with the sample size and with the significance level. These are not three separate rules but one. The four quantities, the effect size, the sample size, the significance level and the power, are bound by a single relation, so that any three of them fix the fourth. This is the engine of the whole chapter: it lets you solve for the one quantity you do not yet know.

Name the four in turn. The effect size $\delta$ is the difference you want to detect, in units of the spread, from the last section. The significance level $\alpha$ is the line you draw for a false alarm, from Chapter 10, almost always set at five in a hundred. The power $1 - \beta$ is the chance of catching the effect, from the first section, often set at a target of 0.80. The fourth is the number of units you measure.

::: definition def:f4-15-sample-size (The sample size)
The **sample size** is the number of independent units measured in a study, written $n$, counted in the biological replicates of Chapter 4 and not in the repeated looks at one unit. For a comparison of two groups it is the number in each group that drives the power, so a study is often described by the size of one group. It is the quantity a planner most often solves for, because the other three are fixed by convention or by the biology before the study starts.
:::

The four lock together through the picture of the two curves in @sec:the-power-of-a-test. Each quantity is a handle on where the curves sit, how wide they are, and where the line falls, and moving one forces the others. @fig:f4-15-four-quantities draws the four as a ring, and its caption gives the direction of each pull.

::: figure fig:f4-15-four-quantities {fig=f4-15-four-quantities width=0.9 alt="Four boxes set in a ring, joined by lines, each box a quantity. The top box reads power, the chance of a catch. The right box reads sample size, how many units. The bottom box reads significance level, the false-alarm rate. The left box reads effect size, the signal over the spread. In the middle a note reads fix any three and the fourth is set. The ring shows that the four are one relation seen from four sides."}
The four linked quantities. Fix any three and the fourth is set. A larger effect is easier to catch, so it raises power. A larger sample narrows the curves, so it raises power. A stricter level, a smaller $\alpha$, moves the line out and lowers power. To reach a higher power with the same effect and level, you must grow the sample. The lines of the ring have no arrowheads, because the one relation can be solved for whichever quantity you leave unknown.
:::

Read the four pulls one at a time, each with the others held still. Grow the effect size and the power rises, because a larger true difference pulls the two curves apart. Grow the sample size and the power rises, because the standard error of Chapter 8 falls with the root of the sample, which narrows both curves. Make the level stricter, a smaller $\alpha$, and the power falls, because the line moves out and hands more of the effect curve to the missed-effect side. Ask for more power and, with the effect and the level fixed, you must grow the sample to get it.

::: example ex:f4-15-which-unknown (Which quantity you solve for)
Three uses of the one relation, each leaving a different quantity unknown. Before a study, you fix $\alpha$ at 0.05, set a target power of 0.80, name the effect size worth finding, and solve for the sample size: this is study planning, the subject of @sec:a-sample-size-calculation. After a study with a sample size already fixed by what you could afford, you put in $\alpha$, the effect size worth finding and that sample size, and solve for the power, to learn what chance the study ever had. Do not put in the effect the study happened to observe, because that is a noisy guess at the true one. Given the level, a sample size and a target power, you can instead solve for the smallest effect size the study could catch. The planner's case, solving for the sample size, is the most useful, because it is the one you can act on before any animal is used.
:::

::: check chk:f4-15-direction
A colleague wants to raise the power of a planned study but cannot gather more units and will not relax the significance level. The effect size is set by the biology. From the four quantities, explain why the colleague is stuck.
:::

So the four quantities are one relation seen from four sides. The next section draws the relation as a curve of power against sample size, which shows at a glance how many units it takes to reach a good chance of success and why too few units leave a study unable to answer its own question.
