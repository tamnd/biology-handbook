---
title: A drop of blood from a heel
---

The first answer lay in wet nappies. From 1959 every baby in Birmingham was tested at the age of six weeks with a paper strip that turns green with phenylpyruvate [@green2021]. But the overflow comes late. The pool in the blood must stand high for some time before enough of it runs over.

The blood is faster. There phenylalanine rises within days of birth. What was missing was a test that is cheap, needs one drop, and can be done a hundred thousand times.

## Bacteria that read a card

Robert Guthrie, a doctor in Buffalo, had a niece with phenylketonuria, who was found only after about a year. Guthrie also knew bacteria [@wachtel2004].

Take the bacterium *Bacillus subtilis* and spread it in a tray of agar. Add a molecule that looks like phenylalanine, and the bacteria do not grow. You have met this in Volume M1: a look-alike blocks, and enough of the true substrate drives it out. So the bacteria grow again if you give them much phenylalanine.

Now lay small discs of blotting paper with dried blood on the agar, one for each baby, and wait overnight [@bhattacharya2014]. @fig:m2-16-guthrie-plate shows a tray in the morning.

::: figure fig:m2-16-guthrie-plate {fig=m2-16-guthrie-plate width=1 alt="A tray of agar with five rows of six discs. The middle row has known amounts of phenylalanine that rise to the right, with halos from none to wide. The other rows hold 24 discs, one for each baby. One of them has a wide halo and the words: test this baby again."}
A tray after one night, drawn and not photographed. Around a disc with much phenylalanine the bacteria have grown and make a pale halo. The middle row holds known amounts, and each baby is read against it. The widths are chosen for the eye.
:::

The middle row is the control in every tray. If its halos are wrong, no disc on the tray can be trusted.

Much of the practical work was done by Ada Susi, a former nurse from Estonia and head technician of the laboratory. The test was ready in 1961, and within two years 400,000 babies in 29 regions had been tested. Thirty-nine of them had phenylketonuria [@bhattacharya2014]. That is $400000/39 \approx 10300$, one in about ten thousand.

**Newborn screening** is the testing of all newborn babies of a population for conditions that can be treated, and in which treatment helps most before the first sign.

::: check chk:m2-16-halo-or-not
On another tray no disc has a halo, neither those of the babies nor those with known amounts. Your colleague says: "Good, all babies are well." What do you answer?
:::

## One disc, many molecules

Today most laboratories use a [[mass-spectrometry|mass spectrometer]] in place of the bacteria. It weighs many small molecules from one disc. So one card can be read for many blocked steps at once: steps of amino acids, of fatty acids, of the urea cycle.

The machine looks for the pool that stands before the block, and often for the ratio of two pools. In phenylketonuria phenylalanine is high and tyrosine is low, so their ratio moves further than either of them [@vanspronsen2021].

## Called back: and then?

"We would like to see your baby again. There is something in the test." What would you want to know first? How likely it is that your child has the condition. Counts can answer this, and Sweden has published them. @fig:m2-16-one-in-how-many shows some of them.

::: lab lab:m2-16-one-in-how-many (A first positive test: how many have the condition?) {kind=data data=newborn-screening minutes=45}
*Question.* Of the babies who are called back after a first positive test, what share has the condition?

*Your prediction.* Write down a percentage for all conditions together, and one for phenylketonuria.

*Steps.*

1. *With a pencil.* The table has six of the 18 groups. "Called back" is a positive screening result. "Has it" means that later tests showed the condition. For each row, divide the second number by the first.
2. The last line is the sum of all 18 rows. Divide again. Is this share the mean of your six shares?
3. *With a computer.* Open `recalls.csv` in a spreadsheet and calculate the share for all 18 rows. Which have a share under one quarter?

| Condition | Called back | Has it | Does not have it |
| --- | --- | --- | --- |
| phenylketonuria and mild forms | 77 | 74 | 3 |
| lack of the enzyme MCAD (burning fatty acids of middle length) | 67 | 59 | 8 |
| lack of the enzyme VLCAD (burning long fatty acids) | 46 | 24 | 22 |
| lack of the carnitine carrier | 107 | 13 | 94 |
| isovaleric acidaemia (breaking down leucine) | 18 | 6 | 12 |
| methylmalonic and propionic acidaemia | 165 | 63 | 102 |
| all 18 groups | 665 | 311 | 354 |

*From counts to an answer.* For all groups $311/665 = 47$ percent. For phenylketonuria it is $74/77 = 96$ percent, and for the carnitine carrier $13/107 = 12$ percent. This share is called the [[predictive-value>|positive predictive value]]. It is no fixed number of a test. It depends on how sharp the test is *and* on how rare the condition is.

*What could be wrong.* With small counts chance is large: 6 of 18 could well have been 3 or 9. Babies whom the test missed do not stand in the table; the programme knows of four. And "has it" includes mild forms [@sorensen2020].
:::

::: figure fig:m2-16-one-in-how-many {fig=m2-16-one-in-how-many width=1 alt="One disc for each baby who was called back, full if the baby has the condition. Phenylketonuria: 74 full and 3 open. Carnitine carrier: 13 full and 94 open. Isovaleric acidaemia with one test: 11 open among 7,334 babies. With a second test: 6 full and 1 open among 993,000 babies."}
One disc for each baby who was called back in Sweden between November 2010 and July 2019. Full discs have the condition [@sorensen2020].
:::

So your second prediction has an answer: 311 of 665. Before the test a baby has a chance of about one in 3,200. After a first positive test it is one in two. The test has told the family much, and it has not told them that their child is ill.

## Why the second test matters

Look at the lower half of @fig:m2-16-one-in-how-many. Isovaleric acidaemia is a block in the path that breaks down the amino acid leucine. Among the first 7,334 babies eleven were called back for it, and *none* had it. What had gone wrong?

Some mothers had been given an antibiotic whose molecule carries a group with five carbon atoms. In the blood of the baby it makes a substance with the same mass as the one that the machine looks for [@sorensen2020]. The machine weighs, and equal mass looks equal.

The laboratory then added a second test. It takes a new disc from the same card, and it separates the two substances before they are weighed. After that there were seven calls in 993,000 babies, and six of the seven were right. In Norway 5,026 samples were positive on the first test for the same reason, and the second test caught them [@tangeraas2020].

::: example ex:m2-16-why-rare-is-hard (Why a rare condition makes many false calls)
Take a condition that one baby in 100,000 has, and a good test. It finds all who have it, and it is wrong for one healthy baby in 10,000. These numbers are made up.

*In one million babies* 10 have the condition, and all 10 are called back. Of the others the test calls about 100.

*The share.* $10/110 = 9$ percent.

*A second test* on the same card that is wrong for one healthy baby in 20 leaves 5 of the 100. Now the share is $10/15 = 67$ percent, and no baby was pricked again.
:::

Every false call "disturbs a family during a sensitive time" [@sorensen2020]. So a programme must weigh. A lower limit misses fewer babies and frightens more families.

::: check chk:m2-16-move-the-limit
Guthrie's old limit was 240 micromoles of phenylalanine in a litre of blood. Many programmes now use 120, the upper end of the usual range [@vanspronsen2021]. What happens to the number of babies missed, to the number of false calls, and to the predictive value? What could a programme do to repair the damage?
:::

## People who grew up with the card

The babies of Guthrie's first trays are now past sixty. A child who is found by the card and treated early grows up with an intelligence in the usual range [@vanspronsen2021]. About 450,000 people in the world have the condition. It is found in one of 4,500 newborn babies in Italy and in one of 125,000 in Japan [@hillert2020].

But ask the people themselves, and you hear that it is not the end of the story. In 2017 a British society of people with phenylketonuria sent out questions, and 338 adults with the condition answered [@ford2018]. More than half of the adults who answered reported trouble with keeping their mind on a task. One wrote that people "don't seem to realise the mental and physical toll it takes on you as a person having PKU". Another would love to say "Let's go out for dinner!" and "not have to sit there thinking of where to go" [@ford2018].

Those who answer a survey may be those with the most to say. The voices are true all the same. What exactly the high phenylalanine does in the brain is still open. It crowds out other amino acids at the carrier into the brain. But "the precise cause of brain dysfunction in PKU is unclear" [@vanspronsen2021].

If a call has made you worry about a child, ask the clinic that made it. No table in a book can tell you what one child has.
