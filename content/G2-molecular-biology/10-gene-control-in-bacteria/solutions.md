---
title: Solutions
---

## Are you ready?

::: answer chk:g2-10-ready
1. The faults lie in two different genes. Each DNA gives the part that the other lacks.
2. A cell with both forms shows the character of the dominant one.
3. It binds there, opens the two strands and begins to make RNA.
4. Allosteric regulation. The bound molecule shifts the protein from one shape to another, and the active site changes with it.
5. Half full, and $10/(10 + 1) = 0.91$, so 91 percent.
:::

## Check yourself

::: answer chk:g2-10-only-lactose
In the first case, since cells from glucose have hardly any LacZ and LacY and must make them first. The cells of the second flask have both already.
:::

::: answer chk:g2-10-longer-pause
There is no second rise, because the cells cannot make LacZ. If lactose shaped proteins that were there already, the enzyme would appear in spite of the stop.
:::

::: answer chk:g2-10-stop-or-start
With an activator lost, the genes would stay closed, with lactose and without. The real mutants without *lacI* read the genes always. So LacI is no activator.
:::

::: answer chk:g2-10-first-molecule
Hardly any. Without LacZ no lactose is turned into allolactose, so nothing lifts the repressor. IPTG needs no LacZ, so with it the cell makes much message.
:::

::: answer chk:g2-10-logic-table
1. Line 5: off, on. Line 6: on, on. Line 7: off, on. Line 8: off, on.
2. Line 5. The repressor comes from the second DNA and holds the operator of the first.
3. Lines 6 and 7. The changed operator keeps on the *Z* beside it, and it does nothing for the *Z* on the other DNA.
:::

::: answer chk:g2-10-new-mutant
The *lacI* gene may make a repressor that holds the operator but no longer binds the inducer. It travels and closes the healthy genes too. (See @exr:g2-10-one-that-never-lets-go.)
:::

::: answer chk:g2-10-broken-repressor-on-glucose
Yes, it makes LacZ on glucose, since there is nothing to lift. The level is lower than on lactose, because CAP helps less. As the enzyme is there already, expect a short pause or none.
:::

::: answer chk:g2-10-tenfold-reading
The level becomes ten times as high. The half-life stays, since the message itself has not changed. The time to half of the new level is one half-life, as before.
:::

::: answer chk:g2-10-dna-from-outside
The repressor of the prophage cannot hold the changed operators. The genes of the new DNA are read, new phages are made, and the cell bursts. The change is in a place, and so it acts in *cis*.
:::

::: answer chk:g2-10-no-reca
It stays silent. The damage does not act on the repressor by itself. It acts through RecA, which helps the repressor to cut itself.
:::

::: answer chk:g2-10-slowest-step
Building up enough protein. The repressor lets go within a short time once the inducer is there, and one reading takes about two minutes. But the proteins must grow from a few molecules to many.
:::

::: answer chk:g2-10-recall
1. They make the proteins for lactose, above all LacZ and LacY.
2. The three genes are read from one promoter into one message.
3. The operator, a stretch of DNA. Allolactose or IPTG makes it let go.
4. Changes in genes for things that travel, such as a protein. A change in a place on the DNA cannot be made good.
5. It keeps the inducer out, and it lowers cyclic AMP. Keeping the inducer out counts more.
6. $s/k$. Only $k$ sets the time.
7. The repressor takes 1 and 2 first and closes *cro*. Cro takes 3 first and closes *cI*.
8. Bring both into one cell. If the healthy character comes back, the faults lie in different genes.
9. On the template strand. The message grows from its 5' end to its 3' end.
10. It has a second shape, and a molecule that binds at one place can change what another place does.
:::

## Problems

::: answer exr:g2-10-four-meals
1. Repressor on, CAP without cyclic AMP for the most part, hardly any LacZ.
2. Repressor off, CAP ready, much LacZ.
3. Repressor off, CAP not ready for the most part, a middling amount.
4. Repressor on, CAP ready, hardly any LacZ.
:::

::: solution exr:g2-10-four-meals
Ask each time whether there is an inducer inside, and whether there is glucose. IPTG gets in without LacY, so glucose cannot keep it out. In the fourth flask CAP is ready to help, but the repressor bars the way.
:::

::: answer exr:g2-10-where-is-the-pause
1. At 0.96.
2. At 2.4.
3. For example, another food such as nitrogen or oxygen ran out.
:::

::: solution exr:g2-10-where-is-the-pause
$0.8 \times 1.2 = 0.96$, and $(0.8 + 1.2) \times 1.2 = 2.4$. In the second rise only $(1.6 - 0.96)/1.2 = 0.53$ of the 1.2 grams of lactose were used.
:::

::: answer exr:g2-10-lifetime-of-ten
1. \qty{6.93}{min}.
2. An eighth, after about 21 minutes.
3. About 37 percent.
:::

::: solution exr:g2-10-lifetime-of-ten
$0.693 \times 10 = 6.93$. Three half-lives are $3 \times 6.93 = 20.8$ minutes, and $1/8 = 0.125$. After one lifetime $\mathrm{e}^{-1} = 0.37$ of the copies are left.
:::

::: answer exr:g2-10-name-the-mutant
1. The gene *lacI*.
2. The operator beside the genes.
3. The gene *lacZ*.
4. CAP, or the place where it binds.
:::

::: solution exr:g2-10-name-the-mutant
In 1 and 2 the brake is gone, and the second DNA tells a protein from a place. In 3 the switch works, and one tool is broken. In 4 the inducer does its work, but the help is missing: compare the first row of the table in @sec:glucose-has-the-first-word.
:::

::: answer exr:g2-10-how-dilute
1. About \qty{15}{nmol/L}.
2. About \qty{1.7}{nmol/L}.
3. No, it would be full nearly always.
:::

::: solution exr:g2-10-how-dilute
Divide the number of molecules by \const{N_A} and by the volume. $8.8/(\const{N_A} \times 10^{-15}) = 1.46 \times 10^{-8}$ moles in a litre, or 14.6 nanomoles. One operator gives $14.6/8.8 = 1.66$. The repressor is above its constant by far. But most of them sit loosely on other DNA.
:::

::: answer exr:g2-10-one-that-never-lets-go
Line 1: off, off. Line 2: off, off. Line 3: on, on, because the changed operator keeps the *Z* beside it on, while the *Z* of the second DNA is off. Yes, $I^\mathrm{S}$ is dominant over $I^+$, and it travels.
:::

::: solution exr:g2-10-one-that-never-lets-go
With an inducer the repressors from $I^+$ let go, but those from $I^\mathrm{S}$ stay. They close each healthy operator in the cell, so the genes stay off. Only a changed operator escapes them.
:::

::: answer exr:g2-10-run-three
1. LacZ: 2.19, 1.97, 3.21, 3.10, 3.20, 4.95, 4.88, 6.72. GltB: 12.0, 13.9, 12.3, 10.7, 11.8, 11.6, 10.3, 13.5.
2. LacZ by a factor of about 2.7, GltB by 0.91.
3. Between 20 and 30 minutes, at the end of the pause.
4. That the samples can be compared: a protein that has no part in the change keeps its share, up to about 15 percent.
:::

::: solution exr:g2-10-run-three
Divide each signal by the sum of its row, for instance $67/30.6 = 2.19$. The means of LacZ are $(2.19 + 1.97)/2 = 2.08$ and $(4.95 + 4.88 + 6.72)/3 = 5.52$, and $5.52/2.08 = 2.65$. For GltB they are 12.95 and 11.8, and $11.8/12.95 = 0.91$.
:::

::: answer exr:g2-10-same-level-other-pace
1. Ten copies each.
2. A: 5 and 9.7 copies. B: 1.3 and 5 copies.
3. A about 208, B about 42. It buys speed: the level of A follows the switch five times as fast.
:::

::: solution exr:g2-10-same-level-other-pace
For A, $k = 0.693/2 = 0.3465$ and $3.465/0.3465 = 10$. For B, $k = 0.693/10 = 0.0693$ and $0.693/0.0693 = 10$. After one half-life each has 5. After five half-lives A has $10 \times (1 - 1/32) = 9.7$. After \qty{2}{min} B has $10 \times (1 - 2^{-0.2}) = 1.3$. In an hour A costs $60 \times 3.465 = 207.9$ copies and B $60 \times 0.693 = 41.6$.
:::

::: answer exr:g2-10-perfect-operator
1. 5'-AATTGTGAGCGCTCACAATT-3', the same 20 letters. Both strands read alike.
2. The first half, AATTGTGAGC.
3. In two.
:::

::: solution exr:g2-10-perfect-operator
Read the strand from its end and swap A with T and G with C. The second half of the natural piece, read on the other strand, is AATTGTTATC. It differs from AATTGTGAGC in the seventh and the ninth letter.
:::

::: answer exr:g2-10-time-to-ninety
1. $t = \ln 10/k$.
2. $\ln 10/\ln 2 = 3.32$, and $s$ has cancelled.
3. About \qty{1.5}{min}.
:::

::: solution exr:g2-10-time-to-ninety
With $m_0 = 0$ the formula is $m = (s/k)(1 - \mathrm{e}^{-k t})$. It is 0.9 of $s/k$ when $\mathrm{e}^{-k t} = 0.1$, so $k t = \ln 10 = 2.303$. One half-life is $0.693/k$, and $2.303/0.693 = 3.32$. For the last part, $5/3.32 = 1.51$ minutes.
:::

::: answer exr:g2-10-inducer-pays
1. About 0.4 percent without cyclic AMP, and about 0.06 percent without the inducer.
2. Each factor counts from a different start. With one signal the cell has less than a hundredth of the full activity.
:::

::: solution exr:g2-10-inducer-pays
$4.8/1100 = 0.0044$ and $0.7/1100 = 0.00064$. A factor says how much a signal multiplies, and not how much is there in the end.
:::

::: answer exr:g2-10-starter-or-stopper
1. More like CAP: without it the genes are not read. It starts them.
2. The healthy copy makes good the loss, so the genes are read when X is there.
3. The genes beside this place are never read, and a second DNA does not help them.
:::

::: solution exr:g2-10-starter-or-stopper
Look at what a *loss* does. If the genes come on, the lost thing was a brake. If they stay off, it was a helper. Arabinose in *E. coli* is such a case, and it convinced geneticists that starters exist [@silhavy2016].
:::

::: hint exr:g2-10-two-ways-to-get-lost
Both losses are proportional to $m$, so you can add the two constants and use the proposition with the sum in the place of $k$.
:::

::: answer exr:g2-10-two-ways-to-get-lost
1. The rate is $s - (k + g)\,m$, and the steady level is $s/(k + g)$.
2. $t_\mathrm{c} = \ln 2/(k + g)$, so $1/t_\mathrm{c} = k/\ln 2 + g/\ln 2 = 1/t_{1/2} + 1/T$.
3. For the message $1/2 + 1/40 = 0.525$, so \qty{1.9}{min}. For the protein \qty{40}{min}.
4. Forget the growth when the half-life is much shorter than the doubling, and the decay when it is much longer. A cell that only stops making a stable enzyme cannot lower it faster than twofold in each generation.
:::

::: hint exr:g2-10-paper-cell
In each step the new number is the old one, plus 4 while the gene is open, minus 0.35 of the *old* one.
:::

::: answer exr:g2-10-paper-cell
1. The numbers go 4, 6.6, 8.29, 9.39, 10.1 and so on, to 11.36 at minute 12. Then they fall: 7.39, 4.8, 3.12, and 0.06 at minute 24.
2. It settles at $4/0.35 = 11.43$, which is $s/k$.
3. Two such cells often differ by several copies. The formula tells the mean of many cells.
:::

::: hint exr:g2-10-plan-the-glucose-test
Find one change that keeps the inducer effect away from the door, and one that makes CAP deaf to cyclic AMP. Then ask what glucose still does.
:::

::: answer exr:g2-10-plan-the-glucose-test
*Measure* the *lac* message or LacZ in growing cells, with cyclic AMP beside it. *Cells and flasks*, each with and without glucose: normal cells with lactose; normal cells with IPTG; cells without repressor; cells with a CAP that needs no cyclic AMP. *Controls*: a gene that neither glucose nor lactose changes, and the same growth phase for all.

| Cells | If only cyclic AMP counts | If the inducer is kept out |
| --- | --- | --- |
| normal, lactose | glucose lowers | glucose lowers |
| normal, IPTG | glucose lowers as much | glucose lowers little |
| no repressor | glucose lowers as much | glucose lowers little |
| CAP without need of cyclic AMP | glucose does nothing | glucose lowers |

The last three rows part the two ideas. Both can act, so read the *size* of each effect.
:::
