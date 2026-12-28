---
title: One hundred people
---

"One quarter less!" says a poster for a medicine at the bus stop. A family laughs on a beach. If your rent fell by one quarter, you would dance.

Now ask the poster a question: one quarter less than what?

## Count the small people

@fig:f12-14-hundred shows one hundred people who take this medicine for a year. The numbers are made up, and they belong to no real medicine. Without it, 4 of the 100 would have fallen ill. With it, 3 do.

::: figure fig:f12-14-hundred {fig=f12-14-hundred width=1 alt="One hundred small people in ten rows of ten. Ninety-four are light and stay well with or without the medicine. Three are dark: they fall ill in both cases. One is red and stands in a ring: they stay well because of the medicine. Two have a cross: they have a side effect. Beside them stand the four counts, 94, 3, 1 and 2."}
One hundred people take a medicine. One is helped, two are harmed a little, and for the rest it changes nothing. The numbers are made up.
:::

For 94 people the medicine did nothing: they would have stayed well without it. And 3 fell ill in spite of it.

The poster is not wrong. Three is one quarter less than four. This way to say it is the *relative risk*: how large is the new risk, measured against the old one? But there is a second way, and the poster leaves it out.

::: definition def:f12-14-absolute-risk-reduction (Absolute risk reduction) {lean="none: a definition in words; no formal statement is made"}
The **absolute risk reduction** is the number of people out of 100, or out of 1,000, who are spared the illness because of the treatment. It is the count without the treatment minus the count with it, for groups of the same size.
:::

Here it is $4 - 3 = 1$ of 100. In other words, about one hundred people take the medicine so that one is spared.

The same quarter can be small or large. Take an illness that strikes 40 of 100, and a medicine that makes it 30. This is again one quarter less, and now 10 of 100 are spared. The poster would say the same.

Nobody can tell you from the picture whether the medicine is worth it. If the illness is grave and the side effect is a dry mouth, one in a hundred can be a good reason. If it is a sniffle against a fall down the stairs, it is not. This needs somebody who knows you. But you can bring the question: *out of 100 people like me, how many does it help, and how many does it harm?*

## The same trial a thousand times

In the picture we saw both lives of the same hundred people. A real trial has two groups of different people, and by chance one group may have worse luck.

::: simulation sim:f12-14-hundred (One hundred people, and trials of three sizes) {sim=hundred}
The program draws the hundred people. Then it plays trials in which the medicine truly takes the risk from 4 of 100 to 3 of 100. With 100 people in each group, the medicine looks better in 59 of 100 trials. In the other 41 it looks useless or even harmful. With 1,000 people in each group it looks better in 88 of 100 trials, and with 10,000 in all of them that were played.

*What it leaves out.* How ill the people are, and who stops taking the medicine. In real life the risk also differs from person to person.

*What to change.* `-without 40 -with 30` is the common illness from above. `-with 4` is a medicine that does nothing. It still looks better in 45 of 100 small trials.
:::

So a small trial of a small effect is not far from a coin. One small study should not change your breakfast.

## A real table

A *rotavirus* gives small children sickness and diarrhoea, and the worst of it is the loss of water. K. Zaman and co-workers tested a vaccine against it in two places, in Bangladesh and in Nha Trang in Viet Nam. Babies were given the vaccine or a placebo by lot, three times. For about 500 days people counted who fell badly ill with this virus [@zaman2010]. @fig:f12-14-four-numbers has the counts.

::: figure fig:f12-14-four-numbers {fig=f12-14-four-numbers width=1 alt="A table with two rows and two columns, drawn as four boxes. Vaccine: 38 babies badly ill, 991 babies in all. Placebo: 71 badly ill, 978 in all. To the right of each row stands a block of one hundred small dots: 4 are dark red in the vaccine row and 7 in the placebo row."}
The four numbers of a real trial [@zaman2010], and the same as babies out of 100, rounded.
:::

::: lab lab:f12-14-trial-table (Read the table of a trial) {kind=data data=rotavirus-trial minutes=30}
*Question.* How many babies out of 100 were spared a severe illness by the vaccine?

*Your prediction.* In the placebo group 71 of 978 babies fell badly ill. Write down your guess: of 100 babies, how many did the vaccine spare?

*Work.* The four numbers stand in @fig:f12-14-four-numbers.

1. Divide the ill babies by all babies of the row, and multiply by 100. Do this for both rows.
2. Subtract. This is the absolute risk reduction, in babies of 100.
3. Divide 100 by it. This many babies had the vaccine for each one who was spared.
4. Divide the count of 100 with the vaccine by the count without it. What part of the illness is left?
5. Now the harm. Within 14 days of a dose, 25 of 1,017 babies with the vaccine and 20 of 1,018 with the placebo had a serious event of any kind, such as a pneumonia. Do the same sum.

*What you should see.* With the vaccine 3.8 of 100 fell badly ill, without it 7.3. So 3.4 of 100 were spared (3.5 if you round first), and about 29 babies had the vaccine for each one spared. About half of the illness is left. The poster would say: "Nearly one half less!" The serious events are 2.5 and 2.0 of 100. Chance often makes a difference as small as this.

*What could be wrong.* The paper gives 48 percent less and not 47, because it also counts for how many days each baby was watched. The true value may lie between 22 and 66 percent, it says. The trial was paid for by a health organisation and by the maker of the vaccine, and the report says so.
:::

::: check chk:f12-14-two-ways
An illness strikes 10 of 100 people a year. With a medicine it is 5 of 100. Say the result in both ways.
:::

::: check chk:f12-14-small-trial
Your cousin sends you a study of a tea with twenty people. Those with the tea had fewer colds. What does the simulation tell you to ask?
:::

*At home.* The next time an advertisement gives you a part, such as "half" or "30 percent less", look for the small print and for the number that it was a part of.

In the lab the harm was too small to see. But what about a harm that strikes one baby in ten thousand? In this trial it would hide. Once it did.
