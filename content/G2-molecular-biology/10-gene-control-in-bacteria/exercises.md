---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-10-four-meals {level=1 kind=context}
A normal *E. coli* has grown for hours in each of these flasks. Say for each whether the repressor sits on the operator, whether CAP holds its cyclic AMP, and how much LacZ you expect: much, little or hardly any.

1. Glucose only.
2. Lactose only.
3. Glucose with IPTG.
4. Glycerol only. (It lifts cyclic AMP.)
:::

::: exercise exr:g2-10-where-is-the-pause {level=1 kind=computation}
A flask holds \qty{0.8}{g/L} of glucose and \qty{1.2}{g/L} of lactose. Each gram in a litre gives an optical density of 1.2. (Made-up numbers.)

1. At which optical density do you expect the pause?
2. At which optical density does growth end, if nothing else runs out?
3. You see the pause at 0.96, but growth ends at 1.6. Name one possible cause.
:::

::: exercise exr:g2-10-lifetime-of-ten {level=1 kind=computation}
A message has a mean lifetime of \qty{10}{min}. (Made-up number.)

1. What is its half-life?
2. The genes close. Which share of the message is left after three half-lives, and how many minutes is that?
3. A friend writes "the lifetime is 10 minutes, so nothing is left after 10 minutes". Which share is left in truth?
:::

::: exercise exr:g2-10-name-the-mutant {level=1 kind=context}
Four mutants of the *lac* operon behave like this in cells with one copy. Name the part that is most likely broken.

1. LacZ, LacY and LacA are made all the time. A second DNA with a healthy *lacI* stops it.
2. LacZ, LacY and LacA are made all the time. A second DNA with a healthy *lacI* does not stop it.
3. LacY and LacA are made with IPTG, but no working LacZ.
4. With IPTG and without glucose, all three proteins are made, but at less than a hundredth of the normal amount. Cyclic AMP is normal.
:::

::: exercise exr:g2-10-how-dilute {level=1 kind=estimation}
A cell of *E. coli* has a volume of about \qty{1}{µm^3}, which is \qty{1e-15}{L}. It holds 8.8 lac repressors of four chains.

1. What is the concentration of the repressor in nanomoles in a litre?
2. What is the concentration of one single operator in the cell?
3. The repressor holds its operator with a dissociation constant far below one nanomole in a litre. Would you expect the operator to be free often?
:::

::: exercise exr:g2-10-one-that-never-lets-go {level=2 kind=context}
There is a third kind of *lacI* mutant, $I^\mathrm{S}$. Its repressor holds the operator well, but its pocket for the inducer is broken. Fill in the table with *on* and *off*. There is no glucose.

| First DNA | Second DNA | No inducer | With inducer |
| --- | --- | --- | --- |
| $I^\mathrm{S}\,O^+\,Z^+$ | none | ? | ? |
| $I^\mathrm{S}\,O^+\,Z^+$ | $I^+\,O^+\,Z^-$ | ? | ? |
| $I^\mathrm{S}\,O^\mathrm{c}\,Z^+$ | $I^+\,O^+\,Z^+$ | ? | ? |

Is $I^\mathrm{S}$ dominant over $I^+$? Does it travel?
:::

::: exercise exr:g2-10-run-three {level=2 kind=data}
Here are three columns of the third run of the lab [@mostovenko2011]. GltB is a part of an enzyme that makes an amino acid.

| Minute | All proteins ($10^9$) | LacZ ($10^6$) | GltB ($10^6$) |
| --- | --- | --- | --- |
| -60 | 30.6 | 67 | 366 |
| -30 | 31.9 | 63 | 444 |
| 0 | 33.0 | 106 | 407 |
| 10 | 31.3 | 97 | 334 |
| 20 | 39.7 | 127 | 470 |
| 30 | 30.3 | 150 | 350 |
| 40 | 33.8 | 165 | 347 |
| 60 | 30.2 | 203 | 409 |

1. Calculate the share of LacZ and of GltB in each row, in thousandths.
2. By which factor does the mean of the last three rows differ from the mean of the first two, for each protein?
3. Between which two rows is the largest step for LacZ? How does this fit a pause of 20 to 30 minutes?
4. What does GltB tell you that LacZ by itself does not?
:::

::: exercise exr:g2-10-same-level-other-pace {level=2 kind=computation}
Message A is made at 3.465 copies in a minute and has a half-life of \qty{2}{min}. Message B is made at 0.693 copies in a minute and has a half-life of \qty{10}{min}. (Made-up numbers.) Both genes open at time zero.

1. What is the steady level of each?
2. How many copies of each are there after \qty{2}{min}, and after \qty{10}{min}?
3. How many copies of each does the cell make in an hour at the steady level? What does the cell buy with the extra cost?
:::

::: exercise exr:g2-10-perfect-operator {level=2 kind=data}
The DNA in the crystal of Lewis and co-workers has this strand [@lewis1996]:

5'-GAATTGTGAGCGCTCACAATT-3'

1. Leave out the first G. Write the other strand of the remaining 20 letters from its own 5' end. What do you see?
2. Which half of the natural operator, 5'-TGGAATTGTGAGCGGATAACAATT-3', was used twice to build it?
3. In the natural operator the second half differs from the first. In how many of the ten letters AATTGTGAGC?
:::

::: exercise exr:g2-10-time-to-ninety {level=2 kind=derivation}
The genes open at time zero, and there is no message yet.

1. Use @prop:g2-10-steady-message to find the time until the message has reached 90 percent of its steady level.
2. Show that this time is about 3.3 half-lives, whatever the synthesis is.
3. A cell needs the message at 90 percent within \qty{5}{min}. What is the longest half-life that it can have?
:::

::: exercise exr:g2-10-inducer-pays {level=2 kind=data}
Use the table of Kuhlman and co-workers in @sec:glucose-has-the-first-word.

1. Which share of the highest activity is left if a cell loses cyclic AMP but keeps the inducer? And if it loses the inducer but keeps cyclic AMP?
2. A friend says: "One of the two signals is enough, since each brings a factor of more than 200." What is wrong?
:::

::: exercise exr:g2-10-starter-or-stopper {level=2 kind=context}
In another bacterium, three genes for the sugar X are read only when X is there. A gene *xreg* lies beside them. In a mutant without *xreg* the three genes are never read, with X or without.

1. Is the product of *xreg* more like the lac repressor or more like CAP?
2. What do you expect in a partial diploid with a broken and a healthy *xreg*?
3. What would you expect from a change that destroys the place on the DNA to which the product binds?
:::

::: exercise exr:g2-10-two-ways-to-get-lost {level=3 kind=derivation}
A molecule in a growing cell gets lost in two ways. It is destroyed with the constant $k$, and it is thinned out by growth, with $g = \ln 2/T$, where $T$ is the time of one doubling. It is made at the constant rate $s$ in each cell volume.

1. Write the rate of change of the number $m$ in a cell volume, and find the steady level.
2. Show that the half-life in the growing cell, $t_\mathrm{c}$, obeys $1/t_\mathrm{c} = 1/t_{1/2} + 1/T$.
3. Take $T$ as \qty{40}{min}. Find $t_\mathrm{c}$ for a message with a half-life of \qty{2}{min} and for a protein that is never destroyed.
4. When may you forget the growth, and when the decay? What does this say about how fast a cell can lower the level of an enzyme?
:::

::: exercise exr:g2-10-paper-cell {level=3 kind=computation}
Take a sheet with many rows, or a spreadsheet. A gene makes 4 copies in each minute, and in each minute 35 percent of the copies that were there are lost. The gene opens at minute 0 and closes after minute 12.

1. Go on in steps of one minute up to minute 24, and draw the number of copies.
2. At which level does it settle, and how does this fit $s/k$?
3. Now play chance. Throw one die for each copy in each minute, and take the copy away on 1 or 2. Add 4 copies a minute. Do it twice for ten minutes from the start. How different are the two cells?
:::

::: exercise exr:g2-10-plan-the-glucose-test {level=3 kind=context}
A colleague says: "In my new strain, glucose stops the *lac* genes only by lowering cyclic AMP." Plan an experiment on one page that can prove this wrong. Name at least four kinds of cells or flasks, the measurement and the controls. Then write a table: what you expect if your colleague is right, and what if the inducer is kept out.
:::
