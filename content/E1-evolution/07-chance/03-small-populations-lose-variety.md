---
title: Small populations lose variety faster
---

Take two flies from one of Buri's bottles in generation 19 and look at their eyes. If the bottle is one of the 58, you know the answer before you look: they match. In generation 0 every bottle held both alleles. The flies have not become better or worse, but they have become more alike. How can we put a number on "more alike", and how fast does it change?

## A number for variety

Reach into a bottle and take one copy of the gene at random. Note which allele it is, put it back, and take a copy again. What is the chance that the two copies differ? If all copies are orange, the chance is 0. If half are orange and half are white, the chance is one half: whatever comes first, the second draw gives the other kind with chance 1/2.

For any share $p$ the rule in words is this. The two copies differ if the first is of our variant and the second is not, or the other way round. The first case has the chance $p$ times $1-p$, and the second has the chance $1-p$ times $p$. Together
$$ H = 2p(1-p). $$ {#eq:e1-07-variety}
We use $H$ as the measure of variety in this chapter. With $p = 0.2$ it is $2 \times 0.2 \times 0.8 = 0.32$. Two random copies differ in 32 of 100 tries.

The number is easy to picture and it does not care about names. It is largest at $p = 1/2$ and falls to 0 at both ends, where only one variant is left.

## One factor for each generation

Now let a generation pass. Take two random copies from the *new* generation, as before. How could they fail to differ although the old generation had variety? There is one new way. You may have picked the same copy twice. With $N$ copies this has a chance of 1 in $N$, and then the two are the same by necessity. In all other cases they are two separate copies, and their parents are two random draws from the old generation. Those differ with the old chance $H$. So a share $1/N$ of the variety is lost, and the rest stays.

::: proposition prop:e1-07-variety-falls (The expected variety falls)
Each of the $N$ copies of a gene in the next generation is drawn at random from the copies of the last generation, and each drawn copy is put back before the next draw. There is no selection, no mutation and no movement from outside. Let $H$ be the chance that two random copies, drawn with putting back, differ now. Then the expected value of this chance in the next generation is $(1 - 1/N)\,H$.
:::

::: proof
Look at the new generation and draw two copies from it with putting back. With chance $1/N$ the second draw hits the same copy as the first, and the two do not differ. With chance $1 - 1/N$ the draws hit two different copies of the new generation. Each of these has its own parent copy, drawn at random and independently from the old generation. So the two differ with exactly the chance that two random copies of the old generation differ, which is $H$. Together the expected chance in the new generation is $(1 - 1/N)\,H$.
:::

::: lean prop:e1-07-variety-falls
:::

The next generation multiplies the expected value by the same factor, whatever variety the first one reached. After $t$ generations the factor has been used $t$ times. So with the variety $H_0$ at the start, the expected variety after $t$ generations is
$$ H_t = H_0 \left(1 - \frac{1}{N}\right)^t. $$ {#eq:e1-07-variety-falls}

::: example ex:e1-07-two-sizes (Twenty copies and a thousand)
Both populations start with $p = 0.2$, so $H_0 = 0.32$.

*Twenty copies.* The factor is $1 - 1/20 = 0.95$. After 20 generations $0.95^{20} = 0.358$ of it is left, and $0.32 \times 0.358 = 0.115$.

*A thousand copies.* The factor is $1 - 1/1000 = 0.999$. After 20 generations $0.999^{20} = 0.980$ is left, and $0.32 \times 0.980 = 0.314$.

The small population has lost almost two thirds of its variety, and the large one 2 percent. The rule is the same for both. Only $N$ differs.
:::

There is a short form that you can keep in your head. Variety falls to one half in about $0.7\,N$ generations. For 20 copies that is 14 generations, and for 1,000 copies about 700. Time in drift is measured by the size of the population.

## Twenty paths in each size

The rule speaks about the mean over many populations. What does one population do? The program of this chapter draws the beads for you, and @fig:e1-07-twenty-paths shows its paths.

::: simulation sim:e1-07-drift-beads (A cup of beads, many times) {sim=drift-beads}
The simulation `drift-beads` holds a cup of $N$ beads, a share 0.2 of them red. It draws $N$ times with putting back, fills the new cup by the notes, and does this for 100 generations. It keeps 20 paths for a cup of 20 and 20 paths for a cup of 1,000. Then it runs the small cup 10,000 times until one colour is left. The check: red is left in 0.2068 of these runs, and the rule of @sec:one-copy-takes-all says 0.2.

Change two things. With `-large 100` the paths of the larger cup spread further. With `-start 0.5` red wins in half of the runs. The program leaves out selection, mutation and movement between populations. The number of copies stays the same for ever, and all parents die when the young are born.
:::

::: figure fig:e1-07-twenty-paths {fig=e1-07-twenty-paths width=1 alt="Two graphs side by side, each with the share of red from 0 to 1 against the generation from 0 to 100. Panel a, 20 copies: twenty jagged lines start at 0.2 and jump widely. Eighteen end at 0, most of them within twenty generations, and two climb to 1. Panel b, 1,000 copies: twenty lines start at 0.2 and spread slowly like a fan. At generation 100 all of them are still between 0 and 1, from 0.02 to 0.61."}
Simulated paths of a neutral variant with a share of 0.2 at the start. (a) Twenty populations of 20 copies. At generation 100 two have only red and 18 have no red. (b) Twenty populations of 1,000 copies. All 20 still have both variants. No variant is better in any of the 40 populations.
:::

Look at the left graph and hide the title with your hand. One line climbs from 0.2 to 1 in 31 generations. It looks as if something pushed it. Nothing did. In the right graph the same rules give a slow spread, and after 100 generations every population still has red beads.

@fig:e1-07-variety-falls puts the mean variety beside the formula. The points come from 10,000 simulated cups of 20 beads, and the curve is @eq:e1-07-variety-falls. They agree. The straight-looking line above them is the formula for 1,000 copies.

::: figure fig:e1-07-variety-falls {fig=e1-07-variety-falls width=0.85 alt="A graph of the chance that two random copies differ, from 0 to 0.35, against the generation from 0 to 60. A curve for 20 copies falls from 0.32 to 0.11 at generation 20 and to 0.015 at generation 60, and round points lie on it. A line for 1,000 copies falls only from 0.32 to 0.30."}
The mean variety in a small and in a large population. Curve and line: the rule. Points: means of 10,000 simulated populations of 20 copies. The variety of the small population halves about every 14 generations.
:::

Do the flies follow the rule too? A bottle has 32 copies, and the start is $H_0 = 0.5$. The rule gives $0.5 \times (1 - 1/32)^{19} = 0.27$ after 19 generations. From Buri's table the mean over all bottles is 0.16. Variety fell in the way that the rule says, but faster. Real flies lose variety as if there were fewer of them than you can count. Keep this in mind; @sec:the-neck-of-the-bottle comes back to it.

## Do it by hand

You can see the difference between a small and a large population in about an hour, with a cup and a handful of beads.

::: lab lab:e1-07-cup-of-beads (Drift in two cups) {kind=home kit=kitchen hazard=1 minutes=60 replicates=5 people=none control="the large cup, with the same start share and the same way to draw, so that only the number of beads differs"}
*Question.* Does a cup of 5 beads lose one of its two colours sooner than a cup of 20 beads, when neither colour is better?

*Your prediction.* Both cups start with a share of 0.4 red. After five generations, in how many of five small cups will one colour be gone? In how many of five large cups? Write both numbers down.

::: safety
Beads, beans and coins can choke a small child or a pet. Work at a table, count the pieces before and after, and keep them away from children under four. Do not eat beans that you have used, because raw kidney beans make people ill.
:::

*You need.* From the kitchen: two cups that you cannot see through, paper and a pen. Also 20 red and 20 white beads of the same size. Dry beans of two colours work if they feel alike. So do two kinds of coin of one size.

*Steps.*

1. Put 2 red and 3 white beads into the small cup. The share of red is 0.4.
2. Shake the cup, look away and take one bead. Note its colour, and *put it back*. Do this 5 times.
3. Count the red notes. Fill the cup again with that many red beads and with white beads up to 5. This is one generation.
4. Go on for five generations, or until one colour is gone. Write one row of the table.
5. Do steps 1 to 4 five times. This makes five small populations.
6. *The control.* Do the same with the large cup: 8 red and 12 white beads, 20 draws in each generation, five generations, five times. This is the long part. Two people can share it, one to draw and one to write.

| Cup | Run | Start | Generation 1 | 2 | 3 | 4 | 5 | One colour gone? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 beads | 1 | 2 | | | | | | |
| 20 beads | 1 | 8 | | | | | | |

*Analysis.* Turn each count into a share. Draw the five small cups as five lines on one graph and the five large cups on another, with the share of red from 0 to 1. For each cup work out $2p(1-p)$ in generation 5, and take the mean of the five small and of the five large cups. The rule gives $0.48 \times 0.8^5 = 0.16$ for the small cups and $0.48 \times 0.95^5 = 0.37$ for the large ones. Your means will differ from these, because five cups are few.

*What could be wrong.* Beads of two sizes are not drawn alike, and then you have made selection without meaning to. A cup that is not shaken gives the same beads twice. If you forget to put the bead back, there is no drift at all. If you look into the cup, your hand may help the colour that you like.

*Cleaning.* Count the beads back into their bag, look under the table, and wash your hands.

*Next.* Add selection. Each time you take a white bead, toss a coin; on heads put it back without a note and draw again. In which cup does the better colour win more surely? @sec:chance-against-a-small-advantage has the answer.
:::

What should you expect? The rule can be worked out exactly for these sizes. After five generations one colour is gone in about 6 of 10 small cups, and in only about 1 of 20 large cups. With five cups of each kind you may well see 2 or 4 small cups instead of 3.

::: check chk:e1-07-halving
A fish population has $N = 400$ copies of a gene in each generation. After about how many generations is half of the expected variety lost? What would you say for $N = 40$?
:::

::: check chk:e1-07-lab-mistake
In the lab, one group did not put the beads back. Their share of red stayed at 0.4 for all five generations. Explain why.
:::
