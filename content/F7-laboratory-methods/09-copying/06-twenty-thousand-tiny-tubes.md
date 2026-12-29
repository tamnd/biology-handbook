---
title: Twenty thousand tiny tubes
---

Take a drop of water, as big as a grain of rice. Shake it with oil in the right way, and it breaks into 20,000 droplets, all of one size, each a nanolitre small [@hindson2011]. If the drop held a few thousand molecules of DNA, most droplets now hold one, or two, or none. Copy in all of them at the same time. A droplet with at least one molecule glows at the end. One with none stays dark.

Now count. You need no curve, no threshold and no slope. You need two numbers: how many droplets, and how many are dark.

::: definition def:f7-09-digital-pcr (Digital PCR) {lean="none: the name of a method"}
**Digital PCR** spreads a sample over many small tubes, wells or droplets, so that a part of them holds no template at all. After the copying each is read as bright or dark, and the number of molecules is found from the share of dark ones.
:::

It is called digital because each droplet says only yes or no.

## Why you cannot count the bright ones

Suppose that 13,000 droplets of 20,000 glow. Were there 13,000 molecules? There were more. Some droplets hold two or three, and they glow only once. The dark ones do not have this trouble: dark means none, and nothing else. So the dark ones carry the count.

What share stays dark? Throw 10 beans at 10 cups, blindly, so that each bean falls into one of the cups. You might think that each cup gets one. Try it, and about a third of the cups stay empty.

::: proposition prop:f7-09-empty-wells (The share of empty wells)
$N$ molecules fall into $w$ wells. Each molecule lands in each well with the same chance, and it does not mind where the others are. Then the expected share of empty wells is $(1 - 1/w)^N$.

Let there be $m$ molecules for each well in the mean, so that $N = mw$. If $m$ stays the same and there are more and more wells, this share comes as near to $e^{-m}$ as you like. So the share of empty wells tells the mean $m$.
:::

::: proof
*One well, one molecule.* The molecule lands in this well with chance $1/w$. It misses it with chance $1 - 1/w$.

*One well, all molecules.* The well is empty if each of the $N$ molecules misses it. The molecules do not mind each other, so their chances multiply: $(1 - 1/w)^N$.

*All wells.* Each well is empty with this same chance. So in the mean this share of the wells is empty. That is the first part.

*Many wells.* Put $N = mw$ and take the natural logarithm of the share: $mw \ln(1 - 1/w)$. For a number $x$ from 0 to 1/2 it holds that $-x - x^2 \le \ln(1-x) \le -x$. Take $x = 1/w$ and multiply by $mw$. Then the logarithm lies between $-m - m/w$ and $-m$. As $w$ grows, $m/w$ goes to 0, and the logarithm goes to $-m$. So the share itself goes to $e^{-m}$.

*Back again.* The number $e^{-m}$ gets smaller when $m$ gets larger. So each share belongs to one mean only, and $m$ is minus the natural logarithm of the share.
:::

For the 10 beans the share is $0.9^{10} = 0.349$, and $e^{-1} = 0.368$. With 20,000 droplets the two agree to four digits.

::: example ex:f7-09-count-the-dark (Count the molecules)
*Example with made-up numbers.* Of 20,000 droplets 7,000 stay dark. Their share is $7000/20000 = 0.35$. So the mean number of molecules in a droplet is
$$ m = -\ln 0.35 = 1.05. $$
In all droplets together there were
$$ 20000 \times 1.05 = 21000 $$
molecules. The bright droplets were only 13,000. If you had counted them, you would have missed 8,000 molecules, more than a third.
:::

@fig:f7-09-dark-wells shows both halves of this thought.

::: figure fig:f7-09-dark-wells {fig=f7-09-dark-wells width=1 alt="Panel a: a field of 200 small round wells with molecules thrown in by a program, in the mean 1.05 for each well. Wells with one or more molecules are bright, and some hold two, three or four points. 70 wells are dark and empty. Panel b: the share of dark wells against the mean number of molecules in a well. The curve falls from 1 towards 0. A dashed path goes from a share of 0.35 across to the curve and down to 1.05."}
(a) A program threw 210 molecules at 200 wells. The bright wells hold at least one, the points show how many. (b) The curve $e^{-m}$, and the way back from a share of 0.35 to a mean of 1.05. Simulated data.
:::

::: simulation sim:f7-09-drops (Counting with empty wells) {sim=drops}
The program `drops` lets molecules fall by chance into 20,000 small wells. The reader sees only which wells are empty and computes the mean $m$ back as $-\ln(\text{share of empty wells})$. The program does this 400 times for each mean and writes the results to `sims/F7/drops/out/`. At a mean of 0.69 half of the wells are empty, 50.17 percent. At a mean of 1 it is 36.79 percent, and the reader finds 1.000 with a spread of 0.006. This spread comes from the wells only. When each sample is taken by chance from a large tube, the spread is 0.009. At a mean of 6 only 0.25 percent of the wells are empty, about 50 wells, and the spread is 0.14. So the method counts best when many wells are empty and many are not.

*What it leaves out.* Real droplets are not all equal in size. Some molecules give no light although they are in a well, and some wells give light with no molecule in them. The program knows which well is empty. A machine must set a limit between dark and bright.

*What to change.* In the folder `sims`, run `go run ./F7/drops -wells 200`. At the mean 0.69 the spread grows from 0.004 to 0.040, because there are 100 times fewer wells. At the mean 6 no well is empty in 236 of the 400 runs. Say what the reader can still conclude from such a run.
:::

## How sure is the count?

The droplets fall by lot, so a second drop of the same solution gives another number of dark ones. Among $w$ droplets with the dark share $s$, the count of dark ones has the standard deviation $\sqrt{w\,s(1-s)}$.

For the example this is $\sqrt{20000 \times 0.35 \times 0.65} = 67$ droplets of 7,000. Carried through to the end, it makes the count uncertain by a little less than 1 percent, about 200 molecules of 21,000. A curve that is off by half a cycle is off by the factor $2^{0.5} = 1.41$.

This is what the tiny tubes are good for: *small differences*. Is it 21,000 or 23,000 molecules? Curves cannot say it well, and droplets can.

## What must be true, and how it fails

*The droplets have one size.* If some are large, they catch more molecules, and the rule is off.

*A single molecule is enough to make a droplet bright.* Here $p$ comes back through a side door. It need not be the same in all droplets, for only the end counts. But a droplet whose molecule is never copied stays dark, and then the count is too low.

*The molecules do not hang together.* Two copies of a gene on one long piece of DNA fall into one droplet and count as one.

*Some droplets must be dark, and some bright.* If all are bright, you know only that there were many. Thin the sample and do it again.

And the old doubt stays. A bright droplet does not say where its molecule came from. The droplets of pure water should be dark, all of them or nearly all, and the paper should give their number.

The thought is older than the droplets. In 1992 Pamela Sykes and co-workers thinned a sample until some tubes stayed without any copies, and they counted from the share [@sykes1992]. In 1999 Bert Vogelstein and Kenneth Kinzler gave the method its name [@vogelstein1999].

The rule comes again in Chapter 11, Reading. There short pieces of sequence fall on a genome, and the share of letters that no piece has hit is the same $e^{-m}$.

::: check chk:f7-09-half-dark
(a) Half of 20,000 droplets are dark. How many molecules were there? (b) Another sample leaves 18,000 droplets dark. How many molecules? (c) In which of the two is the number of bright droplets a fair count, and why?
:::
