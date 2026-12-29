---
title: Keeping the blood near one pH
---

In a laboratory in Syracuse, New York, about 1948, two healthy men eat 10 to 15 grams of a salt with a sharp taste on each day. The salt is ammonium chloride. The liver makes urea from its ammonium, and hydrochloric acid stays behind. By the fourth day one of the men gets out of breath with every effort, although his lungs are sound. Why should an acid in the stomach make a man breathe hard?

## Two kinds of acid

The pH of arterial blood lies between 7.35 and 7.45 [@openstaxacidbase]. That is 45 to 35 nanomoles of hydrogen ions in a litre. Many proteins work badly outside a narrow range. Yet a body makes acid all the time, in two kinds.

The first kind can be breathed out. At rest your cells make about \qty{200}{mL} of carbon dioxide in a minute.

::: example ex:a2-14-two-acids (How much acid in a day?)
A day has 1,440 minutes, so there are $0.2 \times 1440 = 288$ litres of carbon dioxide. A mole of gas fills 22.4 litres at 0 °C. That makes $288/22.4 = 12.9$ moles. With water each molecule can give one hydrogen ion.

The second kind cannot be breathed out. It is sulfuric acid from the sulfur of proteins, and some others. In the man of our example the kidneys passed 71 millimoles of it on a usual day. The ratio is
$$ 12.9/0.071 = 182. $$
So for each acid particle that the kidneys must remove, the lungs remove about 180.
:::

The kidneys matter all the same. The large stream leaves as fast as it is made. The small one has no other way out, and it would add up from day to day.

## Three answers, each slower than the last

The first answer is chemistry. Blood holds the pair of carbon dioxide and bicarbonate, the bicarbonate buffer of Volume F2, Chapter 15. A strong acid meets bicarbonate and becomes carbon dioxide and water. The pH follows from the ratio of the two:
$$ \text{pH} = 6.1 + \log_{10}\frac{[\text{bicarbonate}]}{0.03 \times P}. $$
Here $P$ is the pressure of carbon dioxide in mmHg, and the bicarbonate is in millimoles for each litre. With 24 and 40 the ratio is 20 to 1, and the pH is 7.40. This answer takes less than a second. It uses bicarbonate up, and it cannot make any.

The second answer is breath. Sensors in the arteries of the neck and in the brainstem feel the acid, and you breathe more (Chapter 12, Breathing). The carbon dioxide falls, so the ratio climbs back. This takes minutes. It does not bring back the lost bicarbonate either.

The third answer is the kidney. It takes hours to days, and it is the only one that makes good the loss.

Now we can calculate what the breath of that man was worth.

::: evidence ev:a2-14-acid-days (What does a healthy body do with an acid load?)
*Question.* How do breath and kidneys share the work when much more acid comes in than usual?

*Method.* Otto Sartorius, John Roemmelt and Robert Pitts gave ammonium chloride to two healthy men for five days. One of them, whom we call subject P, took 60 grams in all. That is about three times his own daily acid, on top of it. They measured blood and all the urine each day [@sartorius1949]. We tell this as published work. *Such a load is dangerous without doctors at hand, and nobody should try it.*

*Control.* The days before the salt, with the same food, and the days after it, for the same person.

*Result.* On the fourth day of subject P the bicarbonate had fallen from 24.4 to \qty{10.3}{mmol/L}. The carbon dioxide had fallen from 41.0 to \qty{23.9}{mmHg}, with 70 percent more air breathed. The pH was 7.25 in place of 7.40. The urine became more acid, from pH 5.7 to 4.7. Its ammonium was 34 millimoles on a usual day and 62 on the first day of the load. By the fifth day it was enough to carry the whole load.

*Rules out.* That the lungs repair it all. They kept the pH from falling further, and the bicarbonate went on falling until the kidneys had caught up.

*Open.* Two men are not everybody, and a load for five days is not an illness of many years. The second man had more salt and a smaller change.
:::

::: example ex:a2-14-breath-worth (What was the heavy breathing worth?)
Put the two values of the fourth day into the formula:
$$ 6.1 + \log_{10}\frac{10.3}{0.03 \times 23.9} = 7.26. $$
Measured was 7.25, so the formula fits. Now suppose that he had gone on breathing as before, with the carbon dioxide at 41:
$$ 6.1 + \log_{10}\frac{10.3}{0.03 \times 41} = 7.02. $$
In hydrogen ions this is 95 nanomoles for each litre in place of 55, while the usual value is 40. The breath took away most of the rise. That is why an effort left him out of breath: a part of his air was already in use.
:::

@fig:a2-14-acid shows the same numbers as a picture.

::: figure fig:a2-14-acid {fig=a2-14-acid width=1 alt="Panel a: pairs of bars for one man before the load and on day 4. Bicarbonate falls from 24.4 to 10.3 millimoles for each litre, and the pressure of carbon dioxide falls from 41.0 to 23.9 millimetres of mercury. Panel b: a scale of pH from 6.9 to 7.5 with a grey band from 7.35 to 7.45. A filled point at 7.40 is before the load, a filled point at 7.25 is day 4, and an open point at 7.02 is the calculated value without the extra breath. An arrow from the open point to the filled point is named breath, and an arrow from 7.25 back to 7.40 is named kidneys."}
(a) Bicarbonate and carbon dioxide of subject P. Both fall, so their ratio changes less than either. (b) The pH. Filled points are measured, the open point is calculated. After Sartorius and co-workers [@sartorius1949].
:::

## How a kidney makes good the loss

The kidneys have two jobs here. The first is not to lose what they have. Each day about $180 \times 24 = 4320$ millimoles of bicarbonate go through the filter, and nearly all must come back. The cells of the first coil push hydrogen ions into the tube in exchange for sodium. The hydrogen ion joins a bicarbonate, and carbon dioxide forms. This slips into the cell, and there bicarbonate is made from it and sent to the blood.

The second job is to make *new* bicarbonate, one for each hydrogen ion that leaves with the urine. Here lies a difficulty, and a small calculation shows it.

::: estimate est:a2-14-free-acid (How much acid can swim freely in urine?)
The most acid urine has a pH of about 4.5. That is $10^{-4.5}$ moles, or 0.032 millimoles, of free hydrogen ions in a litre. In 1.5 litres there are $0.032 \times 1.5 = 0.048$ millimoles. But 71 have to go. To carry them freely, a person would have to pass
$$ 71/0.032 = 2219 $$
litres of urine on one day. So nearly all hydrogen ions must leave tied to something else.
:::

Two carriers do it. One is phosphate from food, which takes up a hydrogen ion on the way. The other is ammonia. The cells of the first coil make it from the amino acid glutamine. Ammonia with a hydrogen ion is ammonium, and it cannot easily slip back. In a usual day ammonium carries one half to two thirds of the acid [@hamm2015]. The amount of phosphate is set by the meal. The amount of ammonium can be raised, and this takes the cells some days, since they must first make more of the enzymes. That is why the kidney is slow.

| | Buffer | Breath | Kidney |
| --- | --- | --- | --- |
| Time | less than a second | minutes | hours to days |
| What it changes | nothing in sum, it spreads the acid | carbon dioxide | bicarbonate |
| Where it ends | the bicarbonate is used up | breath cannot rise without limit | urine near pH 4.5 |

The help goes the other way too. If the lungs cannot get rid of enough carbon dioxide, as in some long illnesses, the kidneys raise the bicarbonate over days, and the ratio comes near to 20 to 1 again. So two organs that never touch hold one ratio, each at its own end. That answers your second prediction. The whole balance has its home in Volume A8 ([[acid-base-balance>]]).

::: check chk:a2-14-lost-bicarbonate
A person loses much bicarbonate with diarrhoea. What happens to the pH, to the breath, and later to the ammonium of the urine?
:::

::: check chk:a2-14-ratio
The bicarbonate falls to 12 and the pressure of carbon dioxide to 20. What is the pH? Is this person as well off as someone with 24 and 40?
:::

::: check chk:a2-14-why-ammonium
Why can ammonia answer a load that lasts for a week, and phosphate not?
:::
