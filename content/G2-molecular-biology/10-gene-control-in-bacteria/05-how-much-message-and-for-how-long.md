---
title: How much message, and for how long
---

A switch says on or off. A cell needs an amount. In 2010 Yuichi Taniguchi and co-workers counted messages in single cells of *E. coli*, one glowing spot for each. They took 137 genes that are read much. The means ran from 0.05 to 5 copies of a message in a cell [@taniguchi2010]. A mean of 0.05 says that at any moment only about one cell in twenty holds a copy.

Such small numbers are possible because messages do not last. And that is why the cell can change its mind within minutes.

## Coming and going

Think of a bath with the tap and the drain open. The higher the water stands, the faster it runs out. After a while as much leaves as comes, and the level stays. A message behaves in the same way.

Let $m$ be the number of copies in a cell. The gene gives $s$ new copies in each minute. Each copy has the same chance to be destroyed in each minute, whether it is old or new. So the loss is $k$ times $m$, where $k$ is the decay constant. The change of $m$ in time is what comes minus what goes: $s - k\,m$.

::: proposition prop:g2-10-steady-message (The level of a message)
Let $s$ and $k$ be above zero and constant, let $m_0 \ge 0$ be the number of copies at time zero, and let $m$ change at the rate $s - k\,m$. Then
$$ m(t) = \frac{s}{k} + \left(m_0 - \frac{s}{k}\right) \mathrm{e}^{-k t}. $$
So $m$ comes as close as you like to $s/k$ in the course of time, whatever $m_0$ is. If the synthesis stops at a time when there are copies, half of them are left after $t_{1/2} = \ln 2/k$.
:::

::: proof
Look at the distance from the level $s/k$ and call it $d = m - s/k$. Since $s/k$ is constant, $d$ changes at the same rate as $m$. That rate is $s - k\,m = -k\,(m - s/k) = -k\,d$. Now take the product $d\,\mathrm{e}^{k t}$. By the product rule it changes at the rate $-k\,d\,\mathrm{e}^{k t} + d\,k\,\mathrm{e}^{k t} = 0$. So it keeps the value that it had at time zero, which is $m_0 - s/k$. Then $d = (m_0 - s/k)\,\mathrm{e}^{-k t}$, and this gives the formula for $m$. Since $k$ is above zero, the last factor falls below any small number, so $m$ goes to $s/k$. If the synthesis stops, put $s = 0$ and count time from that moment: $m = m_0\,\mathrm{e}^{-k t}$. Half of the copies are left when $\mathrm{e}^{-k t} = 1/2$, and that is at $t = \ln 2/k$.
:::

This is counting, not yet chemistry. That synthesis is steady, and that a copy has the same chance to be destroyed at any age, are claims about cells. Only measurements can support them.

Two lessons hide in the formula, and @fig:g2-10-message-level shows them. The *level* depends on both numbers, $s$ and $k$. The *time* to get there depends on $k$ only. A message with a short life costs more, since most copies are made to be thrown away. In return the level follows the switch fast.

::: figure fig:g2-10-message-level {fig=g2-10-message-level width=1 alt="Two curves of message copies, from 0 to 10, against minutes, from 0 to 40. The genes open at 0 and close at 20. The curve with a half-life of 2 minutes reaches 10 within ten minutes and falls to almost nothing by 30. The curve with a half-life of 6 minutes rises slowly to 9, and falls slowly, with 1 copy left at 40."}
Two messages with the same steady level of 10 copies, calculated with the formula of the proposition. The genes open at 0 and close at 20 minutes. The short-lived message follows the switch more closely.
:::

This answers your second prediction. The same message is first in both races. The one with the half-life of two minutes had come up faster, and it falls faster too.

::: example ex:g2-10-from-half-life-to-synthesis (From a half-life to the work of a gene)
A message stands at 5 copies in a cell, and its half-life is \qty{2}{min}. (Made-up numbers of a common size.)

*The decay constant.* $k = 0.693/\qty{2}{min} = \qty{0.3465}{min^{-1}}$.

*The synthesis.* At the steady level what comes is what goes: $s = \qty{0.3465}{min^{-1}} \times 5 = \qty{1.73}{min^{-1}}$, so 1.73 copies in a minute, or one each $60/1.73 = 34.7$ seconds.

*After the switch.* Ten minutes after the genes close, five half-lives have passed. $5/2^{5} = 0.156$ copies are left. That is a mean, and copies come and go at random. So about one cell in seven still has a copy, and a few of these cells have two.
:::

::: simulation sim:g2-10-mrna (A message, copy by copy) {sim=mrna}
The program `mrna` follows the copies of one message in 5,000 cells, one copy at a time. The gene is open for 30 minutes and then closes. New copies come at random, 1.73 in a minute on the mean, and the half-life is 2 minutes. These are the made-up numbers of @ex:g2-10-from-half-life-to-synthesis. When the gene closes, a cell has 4.99 copies on the mean, and $s/k$ is also 4.99. Half of these copies are gone after 2.02 minutes, close to $\ln 2/k$. A copy lives for 2.89 minutes on the mean, which is $1/k$. A single cell is far less calm: the first one has 9 copies at minute 18 and 5 at minute 20. Ten minutes after the closing 85.5 percent of the cells have no copy at all. The course is in `sims/G2/mrna/out/`, and the seed is 20270101.

*What it leaves out.* Many real genes make their message in bursts, and then the cells differ more than here. The cells do not grow or divide, which would thin out the copies. A copy is there as a whole or not at all, and no polymerase or ribosome needs time to run along it.

*What to change.* In the folder `sims`, run `go run ./G2/mrna -halflife 10 -synthesis 0.346 -close 100 -end 150`. The steady level is the same. But after 12 minutes a cell has 2.86 copies, where the first gene had 4.89. Then run it with `-synthesis 0.173`, a tenth of the first number. Work out the steady level before you look. How many of the cells have no copy when the gene closes?
:::

## How long do real messages last?

To see how fast something is destroyed, stop its making and watch. The drug rifampicin does this. It keeps RNA polymerase from starting new messages, and polymerases that are already under way finish.

::: evidence ev:g2-10-messages-are-short-lived (The life of thousands of messages)
*Question.* How long do the messages of *E. coli* last, and does the time decide how much of each there is?

*Method.* Huiyi Chen and co-workers added rifampicin to cells growing in broth at \qty{30}{°C}. They took samples from minute to minute and counted the pieces of each message by sequencing [@chen2015].

*Control.* Polymerases that were under way still added to the ends of long messages. The authors followed the wave of the last polymerases along each gene, so that they did not take new pieces for old ones.

*Result.* The lifetimes had a median of \qty{2.8}{min} for 847 messages in fast growth, and \qty{4.6}{min} for 1,259 messages when growth had stopped. These are the corrected values [@chen2015b]. Differences in synthesis explained about two thirds of the differences in level between genes, and differences in decay only about 7 percent.

*Rules out.* That a gene with much message has it mainly because the message lasts longer.

*Open.* Cells with rifampicin are sick cells. Decay in healthy ones may differ.
:::

The numbers have a trap in them. The *lifetime* is the mean time that a copy lasts. The half-life is the time until half are gone. Many copies die early and a few get old, so the mean is longer.

::: example ex:g2-10-lifetime-or-half-life (Lifetime or half-life?)
The mean lifetime is $1/k$, and the half-life is $0.693/k$. So the half-life is 0.693 times the lifetime.

*Chen and co-workers.* $0.693 \times 2.8 = 1.94$ minutes in fast growth, and $0.693 \times 4.6 = 3.19$ minutes when growth had stopped.

*Another study.* Jonathan Bernstein and co-workers used drops of DNA on glass instead of sequencing. Also at \qty{30}{°C} in broth, they found a median half-life of \qty{4.7}{min} [@bernstein2002]. That is $4.7/1.94 = 2.4$ times as long.
:::

Two careful studies of one bacterium differ by a factor above two, and we do not know why. So keep the order of size: a few minutes, from about two to about eight for most messages. Do not trust the second digit.

In the same study the polymerase ran at about 25 letters in a second. The gene *lacZ* has $1024 \times 3 = 3072$ letters for its amino acids, so $3072/25 = 123$ seconds pass until it is read. For 88 of 263 messages that could be judged, the front was already being destroyed before the end was made [@chen2015]. This works only because ribosomes in bacteria start on a message while it is still growing.

The protein stays much longer. When the message is gone, the LacZ in the cell is mostly thinned out by growth: each division leaves half to each daughter. So the genes close within minutes, and the enzyme fades over generations.

## One cell is not the average

Nine repressors, a few messages: with such numbers, chance counts. Paul Choi and co-workers made LacY glow and watched single cells without inducer. Now and then the repressor lets go of the main operator for a moment, while its other arm still holds. One message slips out, and the cell gets a small burst of LacY, mostly fewer than ten. Rarely, a repressor loses both holds, and it takes minutes until one finds its way back. Then hundreds of LacY are made [@choi2008].

LacY brings in more inducer. Below about 375 molecules of LacY a cell falls back. Above, it pulls in so much inducer that the genes stay open. So at a middle dose of an inducer that LacY pumps, you do not get cells that are half on. You get a mixture of cells that are fully on and cells that are off [@choi2008]. Aaron Novick and Milton Weiner had found this all-or-none answer in 1957 [@novick1957].

The mean of a flask cannot show it. You have to look at one cell at a time.

::: check chk:g2-10-tenfold-reading
A change in a promoter makes a gene read ten times as often. What happens to the steady level of its message, to its half-life, and to the time until half of the new level is reached?
:::
