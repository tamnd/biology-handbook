---
title: Two drugs at once
---

In 1947, doctors in Britain gave a new drug to patients with tuberculosis of the lungs. It was called streptomycin, and it was the first drug that killed the tubercle bacillus (*Mycobacterium tuberculosis*) in people. Six months later, 4 of 55 patients with the drug had died, and 14 of 52 patients without it. But the doctors had also tested the bacteria. In 35 of 41 patients on the drug, the bacteria had become resistant [@mrc1948]. Once that had happened, the drug could do no more, and these patients did worse.

There was a second drug, called PAS. It was weaker. Would it help to give the two together?

::: evidence ev:e1-16-two-drugs (Do two drugs together hold back resistance?)
*Question.* Do the bacteria of patients become resistant less often when the patients get two drugs at the same time?

*Method.* The Medical Research Council divided 166 patients at random into three groups. One got PAS, one got streptomycin, and one got both, for three months. Laboratories then tested the bacteria of the patients for six months, whenever bacteria could still be found.

*Control.* The group with streptomycin and nothing else. These patients had the same disease and the same care, and they were chosen in the same way.

*Result.* Resistant bacteria appeared in 33 of 49 patients on streptomycin, and in 5 of 48 on both drugs [@mrc1950].

*Rules out.* The result rules out the idea that resistance to a drug is a fixed cost of using it. What else is given at the same time makes a large difference.

*Open.* The number is not zero. The authors wrote that two drugs do not prevent resistance entirely, and the trial does not say how long the gain lasts.
:::

## Rare times rare

Why does a second drug help so much? Suppose that one bacterium in a million is resistant to drug A by luck, and one in a million to drug B. If the two changes have nothing to do with each other, then only one in a million *millions* is resistant to both. When a lung holds a hundred million bacteria, one drug meets about a hundred that it cannot kill. Two drugs most likely meet none. A cell that survives A is killed by B, and a cell that survives B is killed by A.

These numbers are round ones for the argument. The rule behind them is general.

::: principle prin:e1-16-rare-changes (Several rare changes at once are far rarer than one) {scope="changes that arise on their own, separately from each other, in cells or viruses that carry none of them at the start; every drug reaches every cell" evidence=ev:e1-16-two-drugs}
Suppose that a cell needs several separate rare changes at the same time to survive. Then the expected number of survivors is the number of cells times the chance of each change, one after the other. Each further drug makes it smaller by a large factor.
:::

The scope is where treatments fail. If the drugs are given one after the other, the bacteria can collect the changes one at a time, and each step is easy. If a patient has bacteria that already resist A, then giving A and B is the same as giving B. If one tablet is left out, or one drug does not reach a part of the lung, B works without help there. And a single change that protects against both drugs breaks the rule completely.

## HIV, a virus that never copies itself twice the same

The largest use of this arithmetic is in the treatment of HIV, the virus that causes AIDS.

::: example ex:e1-16-hiv (How many changes can a virus make in one day?)
In an infected person without treatment, about 10 billion new particles of HIV are made each day, and one generation takes less than three days [@perelson1996]. The virus copies its genes with many mistakes: about 3.4 for every 100,000 letters copied [@mansky1995]. Suppose that one change at one given place is enough to survive one drug.

*Step 1. One change.* The chance is about 3.4 in 100,000 for each copy. So the number of new particles that carry it, every day, is about

$$ 10^{10} \times 3.4 \times 10^{-5} = 3.4 \times 10^{5}. $$

These are 340,000 particles a day, with no drug anywhere. A drug on its own meets them on its first day.

*Step 2. Three changes in one particle.* Now the chance is multiplied three times:

$$ 10^{10} \times \left( 3.4 \times 10^{-5} \right)^{3} \approx 4 \times 10^{-4}. $$

This is one particle in about 2,500 days.

*What the numbers do not say.* This is a rough estimate. Not every particle infects a cell, viruses can exchange parts, and some drugs need more than one change. But the gap between 340,000 a day and one in seven years is so wide that the rough estimate is enough. And three drugs also cut the number of copies, so the number at the front falls too.
:::

A trial put the estimate to the test in the 1990s. Doctors divided 97 patients at random into three groups. After 24 weeks, the virus could hardly be found in the blood of 28 of 31 patients who took three drugs together. With one of the three it was 12 of 28, and with the two older drugs 0 of 30 [@gulick1997]. @fig:e1-16-two-drugs shows both trials.

::: figure fig:e1-16-two-drugs {fig=e1-16-two-drugs width=1 alt="Two bar charts with a scale from 0 to 100 percent. Left, tuberculosis, patients with resistant bacteria: one drug 67, from 33 of 49; two drugs 10, from 5 of 48. Right, HIV, patients with almost no virus in the blood after 24 weeks: two older drugs 0, from 0 of 30; one new drug 43, from 12 of 28; all three 90, from 28 of 31."}
Two trials of drugs in combination. (a) Tuberculosis: patients in whom resistant bacteria appeared, a low bar is good [@mrc1950]. (b) HIV: patients with fewer than 500 copies of the virus in a millilitre of blood after 24 weeks, a high bar is good [@gulick1997].
:::

Outside the trials the change was as large. Among 1,255 patients with advanced disease in the United States, 29 in 100 died in a year at the start of 1995. By the middle of 1997, when most took combinations, it was 9 in 100 [@palella1998]. The virus is not gone from these people. When they stop the drugs it comes back, so the treatment lasts for life. But a virus that makes few copies makes few new variants, and it is rarely passed on.

*A note.* This is an explanation and not medical advice. People who live with HIV or tuberculosis should follow the plan of their clinic.

## The same idea in a field

A field can hold as many weeds as a lung holds bacteria. Waterhemp (*Amaranthus tuberculatus*) grows between the maize and soybean of Illinois. When farmers sprayed the herbicide glyphosate year after year, some waterhemp survived it. Researchers read the spraying records of 105 farms. Fields with a mean of 2.5 kinds of herbicide *in one spraying* had 83 times lower odds of resistant seeds some years later than fields with 1.5 [@evans2016]. Changing the herbicide from year to year did not help in the same way.

Farmers chose their own sprays, so this is an observation. Careful farmers may also differ in other ways. The authors also warn that mixtures delay resistance and do not prevent it.

::: check chk:e1-16-one-after-another
A hospital has drugs A and B. Plan 1: every patient gets A until it fails, and then B. Plan 2: every patient gets both. Explain with @prin:e1-16-rare-changes why the plans differ.
:::

::: check chk:e1-16-two-plus-old
Someone's bacteria are already resistant to drug A. The person gets A and B together. How many new changes do the bacteria need to survive?
:::

::: check chk:e1-16-why-random
Why did the Medical Research Council choose the group of each patient at random, and not by how ill the patient was?
:::
