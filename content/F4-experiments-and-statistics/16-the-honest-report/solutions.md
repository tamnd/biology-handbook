---
title: Solutions
---

## Are you ready?

::: answer chk:f4-16-ready
1. A p value is the probability, worked out on the assumption that the treatment does nothing, of a result at least as far from no effect as the one you saw.
2. The significance level is the largest p value you agree to call surprising. You set it before you look so the data cannot talk you into the line that suits them.
3. Either the treatment does nothing, or it works but the study was too small to catch it, a missed effect. A small study has low power, so the missed effect is likely.
4. A confidence interval gives the range the true effect could sit in, so it shows the size of the effect and how sure you are of that size. A p value shows neither.
5. Looking shows the shape, any odd value and whether the group splits, which guards against the wrong test. It can lead you astray if you then pick the test or the hypothesis to fit what you saw and report it as though it had been planned.
:::

## Check yourself

::: answer chk:f4-16-what-the-plan-fixes
The plan should fix the question, the test and the sample size. Fixing the question stops you from swapping in whichever outcome came out well. Fixing the test gives it one chance to pass, so the false-alarm rate stays at the line you chose. Fixing the sample size sets the power in advance and stops the habit of collecting data until the p value dips.
:::

::: answer chk:f4-16-explore-or-test
The preregistered test of the drug on heart rate carries the false-alarm rate the p value promises, because it was named before the data. The age split was found by looking, so it has no such rate. The team should report it as an exploratory finding, a lead for a fresh study to test in advance.
:::

::: answer chk:f4-16-count-false-alarms
About 2 of the 40, since 1 in 20 of 40 is 2. Reporting only those presents chance crossings as real effects, and hides the many tests that failed, so the reader cannot see that chance on its own would throw up about two significant results here.
:::

::: answer chk:f4-16-name-the-fork
Two examples: whether to drop a reading that looks odd, and which of several measured outcomes to test. An honest report fixes the choice in the plan before the data, or reports every branch it tried and labels the unplanned ones as exploratory.
:::

::: answer chk:f4-16-spot-harking
The methods list eight vitamins as measured, but the introduction names only the one that passed as the one expected. With eight tests and no real effect, the chance of at least one false alarm is 1 minus 0.95 to the power 8, about 1 in 3, so one hit in eight is weak evidence. A team that had this one hypothesis first would have little reason to test the other seven vitamins in the same way, or would report what it expected of them too. The p value counts one test and hides that eight were scanned, so it understates how easily chance could have produced the result.
:::

::: answer chk:f4-16-why-prediction-counts
A prediction made before the data gives the data a real chance to go against it. When the effect turns up anyway, the fit is evidence, because it could have failed. A hypothesis cut to fit the data after the fact had no chance to fail on those data, so the fit was certain and adds no evidence.
:::

::: answer chk:f4-16-what-p-hides
The reader cannot tell how large the effect is, which the effect size would supply, and cannot tell how sure the size is, which the confidence interval would supply.
:::

::: answer chk:f4-16-read-intervals
The first interval, from 2.5 to 3.5, pins the effect near 3 units with little doubt. The second, from 0.1 to 5.9, is barely clear of zero and leaves the effect anywhere from tiny to large. You would trust the first more to act on, because it names a size you can rely on, while the second rules out no effect at all but little else.
:::

::: answer chk:f4-16-why-share
Others cannot repeat the analysis, and cannot try the paths the authors left unreported. So no one can confirm the result or build on it with confidence. This matters even if the result is true, because a claim no one can check sits outside the part of science that others can trust and extend.
:::

::: answer chk:f4-16-registered-report
The plan is fixed and reviewed before any data, so there is one named test and no garden of paths to walk, and the hypothesis is on record, so it cannot be told as a prediction after the fact. Because the journal agreed in advance to publish whatever the result is, a no-effect result reaches print instead of the file drawer.
:::

::: answer chk:f4-16-recall
1. The question, the test and the sample size. Fixing them holds the false-alarm rate, gives the test one chance, and sets the power while stopping peek-and-stop.
2. P-hacking is trying many analyses and reporting the one below the line. The garden holds many paths, and one crosses the line by chance, so keeping only that path is running many tests and reporting one.
3. HARKing is presenting a hypothesis formed after the results as though it had been predicted. A predicted effect that is found could have failed, so its fit is evidence; a found effect dressed as a prediction could not fail, so it is not.
4. The p value says only that the data sit badly with no effect. The effect size says how large the effect is and the interval says how sure, which is what a reader needs to judge, compare and pool a result.
5. Reproducibility is that another team with your data and method reaches your result. A registered report fixes the plan before the data and publishes either way, which removes the garden, the backwards story and the file drawer.
6. It hands the split to chance, from Chapter 3. It reports the effect with its confidence interval, from Chapter 8. It names one outcome in a plan and shares its data, both from this chapter. The report as described does not say whether there was a control, or how the number of units was chosen, so ask about Chapters 2 and 15 before you trust it.
:::

## Problems

::: answer exr:f4-16-three-things
The question, the test and the sample size. Fixing the question stops a better outcome being swapped in later; fixing the test gives it one chance so its false-alarm rate holds; fixing the sample size sets the power and stops collecting until the p value dips.
:::

::: solution exr:f4-16-three-things
A plan fixes three things. The question names the one outcome you will test, so you cannot later report whichever of several outcomes came out best. The test names how you will analyse that outcome, so it has one chance to pass and the 1 in 20 false-alarm rate of the line holds. The sample size names how many units you will measure, worked out from the effect you care about and the power you want, so you cannot peek and stop the moment the result looks good.
:::

::: answer exr:f4-16-count-sixty
1. About 3, since 1 in 20 of 60 is 3. 2. Those three crossed the line by chance with no real effect, so reporting them as findings presents noise as signal and hides the 57 tests that failed.
:::

::: solution exr:f4-16-count-sixty
1. Each test crosses the line by chance about 1 time in 20 when nothing is there, so across 60 tests you expect about 60 divided by 20, which is 3, significant by chance on its own. 2. Reporting only those three makes chance crossings look like real effects. A reader who sees three significant results and not the 57 failures cannot tell that this is exactly what chance produces, so the report gives a false picture of the evidence.
:::

::: answer exr:f4-16-which-are-phacking
1. Yes: trying three scorings and keeping the smallest p value runs three tests and hides two. 2. Yes: collecting until the p value dips, then stopping, is a form of many looks that inflates the false-alarm rate. 3. No: running the one planned test and reporting its p value, whatever it is, is the honest case.
:::

::: solution exr:f4-16-which-are-phacking
1. Three scorings give three tests. Keeping the one with the smallest p value and hiding the rest is p-hacking, because the reported p value counts one test while three were run. 2. Peeking after each new unit and stopping the first time the p value falls below the line gives chance many chances to cross it, so the true false-alarm rate is far above the line; this is p-hacking by a stopping rule. 3. Running only the test named in the plan, and reporting its result large or small, runs one test and hides nothing, so its p value means what Chapter 10 says it means.
:::

::: answer exr:f4-16-missing-numbers
The reader cannot tell how large the effect is, supplied by the effect size, and cannot tell how sure the size is, supplied by the confidence interval.
:::

::: solution exr:f4-16-missing-numbers
The word significant says only that the p value fell below the line, so the data sit badly with no effect. It does not say how large the effect is: that is the effect size, the difference in the units measured. It does not say how sure you are of that size: that is the confidence interval, the range the true effect could sit in. Without both, a significant result could be large and solid, small and solid, or barely clear of zero, and the reader cannot tell which.
:::

::: answer exr:f4-16-harking-define
HARKing is presenting a hypothesis you formed after seeing the result as though you had predicted it before collecting the data. A sign is a paper whose methods list many measured outcomes while the introduction names as expected only the one that came out significant.
:::

::: solution exr:f4-16-harking-define
HARKing, short for hypothesising after the results are known, is dressing a finding as a prediction. You notice an effect while looking at the data, then write the paper as though that effect was what you set out to test. A telltale sign is a mismatch between the methods and the introduction: the methods show that many outcomes were measured, but the introduction predicts only the single outcome that passed. The sign is not a verdict: a team can measure many outcomes for good reasons. But then an honest paper says what it expected of each one and reports them all.
:::

::: answer exr:f4-16-forking-paths
1. Eight paths, since two choices at each of three forks give 2 times 2 times 2. 2. If the paths were independent, the chance that at least one passes is 1 minus 0.95 to the power 8, about 0.34, roughly 1 in 3. 3. Reporting only the path that passed hides that up to eight were walked, so the result looks far surer than it is.
:::

::: solution exr:f4-16-forking-paths
1. Three forks, each with two branches, give 2 times 2 times 2, which is 8 whole paths. 2. The chance that one path fails to reach the line is 0.95. If the eight paths were independent, the chance that all eight fail is 0.95 to the power 8, about 0.66, so the chance that at least one passes is about 0.34, close to 1 in 3. The paths share one data set, so they are not fully independent and the true chance is a little lower, but it is far above the 1 in 20 the line promises for a single test. 3. A worker who walks the paths and reports only the one that passed has run many tests and kept the lucky one, so the reported p value understates how easily chance on its own could have produced it.
:::

::: answer exr:f4-16-two-intervals
1. The first interval, 2.5 to 3.5, pins the effect near 3 with little doubt; the second, 0.1 to 5.9, leaves it anywhere from near zero to large. 2. Trust the first more, because it names a size you can rely on. 3. The word significant says only that each interval missed zero, so it cannot show that one interval is tight and the other wide.
:::

::: solution exr:f4-16-two-intervals
1. A confidence interval is the range the true effect could sit in. The first interval is short and far from zero, so the effect is near 3 units with little doubt. The second is wide and almost touches zero, so the effect could be tiny or could be large; the study could not tell. 2. You would act on the first, because it names a size you can rely on, while the second rules out no effect at all but leaves the size open. 3. Both intervals miss zero, so both p values fall below the line and both reports say significant. The two p values are far apart, a tiny one for the first and about 0.04 for the second, but the word marks only the side of the line. It does not say how wide the interval is, so it hides that one effect was pinned down and the other was not.
:::

::: answer exr:f4-16-same-p
1. The first found a small drop of 1 millimetre of mercury, pinned between 0.1 and 1.9; the second found a larger drop of 12, but loosely, between 1 and 23. 2. The matching p values say only that each crossed the line; they say nothing about size or certainty. 3. The second gives a reason to look further but not yet to act, and the first says the effect is almost too small to matter.
:::

::: solution exr:f4-16-same-p
1. Read each study by its effect and interval. The first, on 1,000 patients, found a drop of 1 millimetre of mercury with a tight interval from 0.1 to 1.9, so the effect is small whichever end of the interval you take. The second, on 40 patients, found a drop of 12 with a wide interval from 1 to 23, so the effect may be large but the study could not pin it. 2. A p value of 0.03 means only that the result sat badly enough with no effect to cross the line. It is the same in both because both cleared the line, but the size and the certainty differ, and those are what matter. 3. Neither on its own settles treatment: the first shows an effect almost too small to matter, and the second is too loose to rely on and calls for a larger study before acting.
:::

::: answer exr:f4-16-write-a-plan
A good plan names the question (does seaweed feed raise fruit yield against plain water), the one comparison (fed group against water group), the outcome (fruit mass per plant), the number of plants in each group, and the line for significance, all before planting. Fixing the outcome and the test guards against p-hacking. A thing noticed while looking, such as larger leaves, belongs in a later study.
:::

::: solution exr:f4-16-write-a-plan
1. A plan might read: I will grow 20 tomato plants, assign 10 at random to a weekly seaweed feed and 10 to plain water, grow them alike in all else, and after the season compare the total fruit mass per plant between the two groups with one two-sample test at a line of 1 in 20. The 10 plants in each group are only an example: the number should come from the smallest gain the gardener cares about and the spread between plants, as Chapter 15 shows. 2. Fixing the single outcome, fruit mass per plant, stops the gardener from later reporting height, or leaf count, or fruit number, whichever passed. Fixing the one test and the sample size in advance gives the test one chance and stops peek-and-stop. 3. The gardener might notice that the fed plants had greener leaves or ripened sooner. That is a lead for a later study with its own plan, not a result of this one, because it was not what the plan set out to test.
:::

::: answer exr:f4-16-peeking
1. Each peek is a fresh chance for the p value to dip below the line by chance, so testing after every animal gives many chances and the true false-alarm rate climbs far above the line. 2. The plan should fix the sample size in advance, and the test should be run once, at that size. 3. Chapter 15.
:::

::: solution exr:f4-16-peeking
1. A single test at a fixed sample size crosses the line by chance about 1 time in 20. When you test after every new animal and stop the first time the p value dips, you give chance a new try at each step, and sooner or later a run of noise pushes the p value below the line. So the chance of a false stop is far above 1 in 20. 2. The cure is to fix the sample size in the plan, from the effect you care about and the power you want, and to run the test once, at that size, not after each animal. 3. Chapter 15 shows how to choose the sample size in advance from the power.
:::

::: answer exr:f4-16-judge-headline
1. Coffee was one of forty things tested, and about two of forty cross the line by chance with no real effect, so one significant result among forty is weak on its own. 2. The report would need to show that coffee was named in a plan before the data, with its test fixed, as the one outcome. 3. A reader could look for a preregistered plan, or check whether the paper reports all forty tests or only coffee.
:::

::: solution exr:f4-16-judge-headline
1. Testing forty foods against lifespan runs forty tests. With no real effect anywhere, about forty divided by twenty, which is two, cross the line by chance, so a single significant result for coffee is no more than chance gives and is weak evidence on its own. 2. For the coffee result to carry its stated false-alarm rate, the study would have to show that coffee was the one outcome named in a plan fixed before the data, not the survivor of a scan of forty. 3. A reader can tell the two apart by looking for a dated, preregistered plan naming coffee, and by checking whether the paper reports all forty results or shows only the one that passed.
:::

::: hint exr:f4-16-registered-report-design
Split the work in two by the moment the data are collected. Ask what the journal can judge before any data exist, and what is left to fill in after. Then check each fault of the chapter against that split: the garden, the backwards story, and the unpublished no-effect result.
:::

::: answer exr:f4-16-registered-report-design
Before data, the laboratory submits the question, the hypothesis, the design, the one planned test and the sample size, and the journal reviews and accepts this plan. After data, it submits the result of the planned test, with the effect and its interval. The fixed plan leaves no garden to walk and puts the hypothesis on record before the result, and the promise to publish either way keeps a no-effect result from being buried, so the record of the field stops leaning towards effects that happened to pass.
:::

::: hint exr:f4-16-replication
Two causes from the chapter push a second, planned study towards smaller and fewer effects: the first studies could pick from many paths, and the ones that reached print were the ones that passed. Then ask what a team needs on record to repeat a study at all.
:::

::: answer exr:f4-16-replication
Two reasons: the first studies could walk the garden of forking paths and report the path that passed, which lifts reported effects, and the studies that reached print were the ones that crossed the line, so the record started high. A repeat with a planned sample, one fixed analysis and a promise to report the result either way strips both away, so it finds smaller and fewer effects. This does not mean the first studies lied, because flexible analysis, the file drawer and small samples all push this way without any dishonesty. The project could repeat the studies only because enough of each one's method was on record to follow it.
:::

::: hint exr:f4-16-harking-paper
Read the methods for how many outcomes were measured, and the introduction for how many were predicted. A gap between the two is the sign to weigh. Then write the one-line plan the authors could have fixed in advance.
:::

::: answer exr:f4-16-harking-paper
A strong answer names the measured outcomes and the one reported, then weighs the signs: many outcomes measured but one predicted points to HARKing, and a single significant result pulled from many tests points to p-hacking. It describes a plan the authors could have preregistered, naming the one outcome, the test and the sample size, and says that a reader could then set the planned test against the reported result and see that the prediction came first.
:::

::: hint exr:f4-16-preregister-your-own
Write the plan where you cannot quietly change it, for example on dated paper you photograph, before the first throw. Fix the outcome as one number per throw, decide the number of throws for each design in advance, and run only the planned comparison. Keep anything you notice afterwards in a separate note marked exploratory.
:::

::: answer exr:f4-16-preregister-your-own
A good write-up shows a dated plan written before any throw, fixing the comparison (folded against plain), the outcome (distance per throw), the number of throws for each design, and the line for significance. It reports the planned comparison once, with the mean distance of each design and a rough interval, whatever the result. It then keeps a separate note of anything noticed while looking, such as the folded plane veering left, labelled as found after the fact, with a line on how a fresh study would test it with its own plan.
:::
