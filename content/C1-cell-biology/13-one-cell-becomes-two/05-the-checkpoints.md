---
title: The checkpoints
---

The cycle runs in a fixed order, and the order must hold even when something goes wrong. A cell must not copy its DNA twice, must not try to split before the copy is done, and, above all, must not pull its chromosomes apart before every one is gripped from both sides. The cell holds itself back at a few points until the step before is truly finished. Such a point is a **cell cycle checkpoint**: a place in the loop where the cell checks that a condition is met, and waits there until it is.

There are three main checkpoints, shown in @fig:checkpoints-map.

- At the G1 checkpoint, near the end of G1, the cell asks whether it is large enough, whether its DNA is undamaged, and whether its surroundings favour division. If not, it waits in G1, sometimes for the life of the cell. This is the point at which most of your cells have stopped.
- At the G2 checkpoint, the cell asks whether all its DNA has been copied, once and in full, and whether any of it is damaged. If a copy is incomplete or broken, the cell waits in G2 and tries to mend it before mitosis.
- At the [[spindle-checkpoint>|spindle checkpoint]], in mitosis, the cell asks whether every chromosome is gripped by the spindle from both poles. Until the last one is attached, it does not begin anaphase.

::: figure fig:checkpoints-map {fig=c1-13-checkpoints-map width=0.75 alt="The cell cycle clock from section 2, with three gates drawn on the loop. A gate near the end of G1 is labelled G1 checkpoint, is it large enough and is the DNA sound. A gate at the end of G2 is labelled G2 checkpoint, is all the DNA copied and undamaged. A gate inside M, between metaphase and anaphase, is labelled spindle checkpoint, is every chromosome gripped from both sides. Each gate has a stop sign that lifts when the condition is met."}
The three main checkpoints on the loop. Each is a gate that stays shut until its condition is met. The spindle checkpoint sits between metaphase and anaphase: it holds the cut of the sister glue until the last chromosome is attached.
:::

The spindle checkpoint is the one you can see most directly, so we look at how we know it is real. The question is sharp: does a single chromosome that is not yet gripped hold the whole cell back, or does the cell split on a timer and risk leaving a chromosome behind?

::: evidence ev:one-kinetochore (Can one unattached chromosome hold the whole cell back?)
*Question.* A cell in mitosis has lined up all its chromosomes but one, which is still gripped by only one pole. Does the cell wait for that one chromosome, and if so, what is it waiting for?

*Method.* Conly Rieder and his co-workers filmed dividing cells of a rat-kangaroo kidney line, PtK1, which have few and large chromosomes that are easy to follow. They measured the time from the moment the last chromosome became fully gripped to the start of anaphase. Then, in cells with a single chromosome still attached to only one pole, they used a fine laser to destroy that chromosome's unattached kinetochore, the one grip that was still missing.

*Control.* Cells in which the lone chromosome was left untouched, and attached on its own, served as the comparison. Cells in which the laser was aimed near but not at the kinetochore showed that the laser itself did not force the split.

*Result.* A cell with even one chromosome gripped from only one side did not begin anaphase; it waited. Once the last chromosome was fully gripped, anaphase began about \qty{20}{min} later, a fixed delay. When the laser destroyed the lone unattached kinetochore, so that no unattached kinetochore was left, the cell began anaphase about \qty{20}{min} after, as though attachment were complete [@rieder1995]. In the companion study the time from the last attachment to anaphase was steady, and the wait grew with how long any kinetochore stayed unattached [@rieder1994].

*Rules out.* It rules out a cell that splits on a fixed timer regardless of the chromosomes. It rules out each chromosome triggering its own split by itself. A single unattached kinetochore sends a wait signal that holds the whole cell.

*Open.* The experiment does not show the molecules that carry the wait signal, nor how the last attachment switches it off. Those are the subject of Volume C5.
:::

So the cell does wait, and the second prediction has its answer: a cell that has not gripped every chromosome should wait, because splitting on time would send the wrong number of chromosomes to the new cells, and a cell with the wrong number usually dies or grows out of control. The spindle checkpoint is the cell's guard against exactly this.

The engines that drive the loop forward, and the molecules that open and shut these gates, are built from proteins called [[cyclin>|cyclins]] and their partners. How they work, and what happens when a checkpoint fails and a cell divides out of control, is the story of Volume C5. For this chapter the idea is enough: the cycle does not run blind, but stops at each gate until the step before is done.

::: check chk:cut-glue-early
Suppose a drug cuts the glue between the sisters while one chromosome is still gripped by only one pole. The spindle checkpoint cannot stop it. What goes wrong with the two new cells?
:::

::: check chk:why-g2-check
Why does it matter that the cell checks at the G2 checkpoint whether all its DNA has been copied, before it enters mitosis? What could happen if it skipped this check?
:::
