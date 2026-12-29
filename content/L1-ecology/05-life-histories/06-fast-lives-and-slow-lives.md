---
title: Fast lives and slow lives
---

In your mind, put a house mouse on one hand and a little brown bat on the other. (Do not do this with real ones: wild mice and bats can carry disease.) The mouse weighs about 20 g and the bat about 10 g. The mouse can breed at six weeks and may have 38 young in a year. The bat breeds for the first time at seven months and has one young in a year. The oldest mouse on record reached 4 years, and the oldest bat of this kind 34 years [@demagalhaes2024]. What do you see when you put many species on one page?

## Six hundred dots

AnAge is an open database of how long animals live. For 592 species of mammal it holds good numbers for the mass, the age at which females mature, the young in a year, and the longest life on record [@demagalhaes2024]. Sort the species into three groups by the age at maturity.

| Females mature | Species | Age at maturity | Young in a year | Longest life |
| --- | --- | --- | --- | --- |
| before 1 year | 242 | 183 days | 7.5 | 8.7 years |
| from 1 year to under 3 years | 220 | 548 days | 1.3 | 21.8 years |
| at 3 years or later | 130 | 1,486 days | 0.5 | 37.5 years |

The numbers in the last three columns are medians: half of the species of the group lie below, and half above. Mammals that mature late have few young in a year and long records of life. @fig:l1-05-fast-slow shows the first two numbers for each species.

::: figure fig:l1-05-fast-slow {fig=l1-05-fast-slow width=1 alt="A cloud of 592 grey dots, one for each species of mammal, with the age of the female at maturity from 20 days to 30 years on the axis below and the young in a year from 0.1 to 100 on the axis at the left. The cloud falls along a straight line from the house mouse at the top left to the human, the African elephant and the bowhead whale at the bottom right. The little brown bat stands under the line."}
Fast lives and slow lives. Each dot is one species of mammal. On both axes equal steps mean equal ratios. The line is the straight line that fits the dots best. Data: AnAge, build 15 [@demagalhaes2024].
:::

A species near the top left matures early, has many young in a year and has a short record of life. People call this a *fast* life. A species near the bottom right has a *slow* one. No mammal of the list matures after five years and has more than three young in a year. None matures before four months and has only one.

The line says that a mammal that matures ten times later has 8.4 times fewer young in a year. It is a mean and not a rule. For the house mouse the line gives 20 young in a year, and the database has 38. For the little brown bat it gives 4.5, and the database has 1.

## Is it all a matter of size?

Perhaps the cloud says no more than "large animals are slow". To test this, ask for each species whether it matures late *for its mass*, and whether it has few young *for its mass*. If size were everything, no link would be left between the two answers.

A link is left. The correlation between age at maturity and young in a year is $-0.82$ on the ratio scales of the figure. It is $-0.69$ after the part that goes with the mass is taken out of both. Recall from Volume F4 that a [[correlation]] of $-1$ is a perfect falling line, and 0 is no straight line at all. So mass explains a part of the pattern, and a large part remains. This is a comparison, and it does not say what causes the pattern. Related species are alike, so 592 dots are far fewer than 592 independent cases.

Bats show best that mass is not everything.

| Species from 5 to 50 g | Number | Age at maturity | Young in a year | Longest life |
| --- | --- | --- | --- | --- |
| Rodents | 40 | 68 days | 13.6 | 5.5 years |
| Shrews and their relatives | 7 | 84 days | 14.0 | 3.1 years |
| Bats | 35 | 365 days | 1.0 | 16.5 years |

Again these are medians. The bats have one young a year, as a deer does, and records three times as long as those of the rodents. @fig:l1-05-old-bats shows each species.

::: figure fig:l1-05-old-bats {fig=l1-05-old-bats width=1 alt="A cloud of 592 dots, one for each species of mammal, with the adult mass from 1 gram to 100 tonnes on the axis below and the longest known life from 1 to 200 years on the axis at the left. A line rises slowly to the right. Most of the 49 coloured dots of the bats stand above it. Labels mark the little brown bat, the naked mole-rat, the house mouse, the human and the bowhead whale. An arrow at one bat goes up from 5.6 to 13 years."}
Bats live long for their size. The line fits all 592 species. Coloured dots are the 49 bats, and on average their record is twice as long as the line gives for their mass. The arrow shows *Molossus molossus*, whose record grew from 5.6 to at least 13 years when people looked longer [@demagalhaes2024; @lonergan2026].
:::

Why are bats slow? A common explanation follows the idea of this chapter. An animal that flies meets fewer hunters, so its adults die less often, and waiting pays. It fits, but bats also differ from mice in other ways: some of them sleep through the winter, for example. A comparison of 49 relatives cannot tell the causes apart, because all bats share much from one common ancestor.

## A record is not a usual life

The axis at the left shows the *longest* life that anyone has written down. Most records of the list come from animals in captivity, and a record grows when people watch more animals for more years. For the bat *Molossus molossus* the database had 5.6 years. In Panama a female that was tagged as an adult in 2012 came into a net again in 2024, so it was at least 13 years old [@lonergan2026]. The bats had not changed. The watching had.

So a small number may mean a short life, or it may mean that few people have looked. The cloud as a whole is safer: it runs from about 2 to 211 years, and an error by a factor of two moves a dot by a small part of that.

## The story of r and K

Around 1970 many ecologists had a neat explanation for such patterns. In a growth model of the next two chapters, $r$ stands for the speed of growth in an empty place, and $K$ for the number that a full place can hold. Empty places, so the argument went, select for fast growth, and full places for success in the crowd [@pianka1970]. Books made two lists out of this: "r-species", which are small, early and have many young, and "K-species", which are large, late and have few.

The lists led research through the 1970s. By the early 1980s models with the risk of death at each age had taken over [@reznick2002]. You met a small one in @sec:breed-once-or-many-times. But the old idea also said that crowding and food matter, and the guppies in @sec:guppies-above-the-waterfall say so too. So take "a K-species" in a book as a short word for "slow", and not as an explanation.

Plants do not lie on one line at all. A study of 418 species of plants found two axes that vary with little regard to each other. One runs from fast to slow, and the other goes with how often and how much the plants reproduce. Together they hold 55 percent of the variation [@salguerogomez2016].

::: lab lab:l1-05-fast-or-slow (Ten mammals on one page) {kind=data data=mammal-lives minutes=45}
*Question.* Do ten mammals lie on one line from fast to slow, and which of them leave the line?

*Your prediction.* Before you look at the numbers, write the ten names of the table below in order, from the fastest life to the slowest.

*Work.* Use the table below, which is taken from the data set [@demagalhaes2024]. You need squared paper and a pencil.

1. Work out the number of young in a year for each species: young in a litter times litters in a year.
2. Draw two axes. On the axis below, write 10, 100, 1,000 and 10,000 days at equal distances. On the axis at the left, write 0.1, 1, 10 and 100 young in a year at equal distances. Equal steps now mean equal ratios.
3. Put in the ten dots with their names. For a value between two marks, remember that 3 lies about half way between 1 and 10.
4. Draw by eye the straight line that fits best.
5. Which species lie farthest from your line, above and below? Compare the order along the line with your prediction.

*What could be wrong.* Each number is one value for a whole species, and populations differ. In the naked mole-rat one female of a colony has nearly all the young, so 24.5 young in a year is not the number of a usual female. Another ten species can give another line.

*Next.* Open `mammals.csv` in a spreadsheet and choose one order, such as the primates. Does the pattern hold inside it?
:::

| Species | Mature (days) | Young in a litter | Litters in a year | Mass | Longest life (years) |
| --- | --- | --- | --- | --- | --- |
| House mouse | 42 | 7 | 5.4 | 20.5 g | 4 |
| Norway rat | 90 | 9.9 | 3.7 | 300 g | 3.8 |
| Eurasian shrew | 198 | 6 | 1.9 | 9 g | 3.2 |
| Little brown bat | 210 | 1 | 1 | 10 g | 34 |
| Naked mole-rat | 228 | 7 | 3.5 | 35 g | 31 |
| Water buffalo | 502 | 1.375 | 1 | 725 kg | 34.9 |
| Red deer | 852 | 1 | 0.9 | 200 kg | 31.5 |
| African elephant | 4,018 | 1 | 0.2 | 4.8 t | 65 |
| Human | 4,745 | 1 | 0.3 | 62 kg | 122.5 |
| Bowhead whale | 8,212 | 1 | 0.3 | 100 t | 211 |

::: check chk:l1-05-forty-nine-bats
Why is it unfair to say that 49 species of bats give 49 tests of the idea that flying makes lives slow? What other group of animals would you look at to get a second test?
:::
