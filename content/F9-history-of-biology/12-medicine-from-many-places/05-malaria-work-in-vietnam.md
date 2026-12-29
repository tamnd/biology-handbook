---
title: Malaria work in Vietnam
---

*This section tells of illness and of a death in war. You may stop here, or read it with another person. It is history and not medical advice.*

At the end of 1966 a professor of 56 years left Hanoi for the south with twelve members of his staff. Đặng Văn Ngữ had already done much. As a young man he had worked with moulds in Japan. In 1950, during the war against the French, he made penicillin in the forest of the north. Later he built up the institute for malaria in Hanoi. The newspaper that tells his life gives two years for its start, 1955 and 1957. By 1964 the share of people with malaria in the north had fallen 15 to 20 times on average, it says [@nhandanngu].

The method of those years was wide and patient: find the sick, treat them, spray the houses against mosquitoes, and do it again. In the forests of the south, in the middle of the war, there was no such time. So he worked on a vaccine that would protect soldiers and villagers, and took the first dose himself. On 1 April 1967 American bombs killed him in the mountains near Huế, the city where he was born [@nhandanngu]. The state news agency writes in plain words that the vaccine had not yet succeeded [@vnangu]. There was no good vaccine against malaria anywhere at that time.

## The worst year

In 1991 Vietnam counted 1,672,000 cases of malaria and 4,650 deaths [@thanh2010]. The parasite had become resistant to chloroquine in almost all places where it lived [@achan2011]. The new medicine from China was little known in the world. What do you do when you have a promising medicine and little evidence?

Two things were done at the same time. The first was to make it. Sweet wormwood has the name *thanh hao hoa vàng* in Vietnam. Groups from four state bodies worked for nearly ten years on planting it and on drawing out the substance. In the year 2000 their work received a Hồ Chí Minh Prize. The newspaper that reports this names 16 groups of institutions and no person [@baodanang2015]. By the end of the 1980s Vietnam made its own artemisinin [@white2015].

The second thing was to test it. In a hospital in Hồ Chí Minh City, Keith Arnold, Trần Tịnh Hiền and their colleagues gave 62 patients with malaria either artemisinin or quinine, and lots decided which. Artemisinin cleared the blood in 42 hours on average and quinine in 68. But the parasites came back in 16 of 32 patients after artemisinin, and in 6 of 30 after quinine [@arnold1990]. So the fast medicine was the one after which the illness returned more often. Today we know why. Artemisinin leaves the body within hours, and a few parasites survive. A second medicine, which stays longer, has to finish the work.

## Does it save lives?

A clear blood sample is not yet a life saved. For severe malaria, two large trials asked the hard question, and @fig:f9-12-two-trials shows both.

::: figure fig:f9-12-two-trials {fig=f9-12-two-trials width=1 alt="Two pairs of horizontal bars with one scale from 0 to 25 deaths of every 100 patients. Vietnam, 1996: quinine 17.0, from 47 of 276; artemether 12.7, from 36 of 284. Four countries, 2005: quinine 22.4, from 164 of 731; artesunate 14.7, from 107 of 730. Beside the first pair stand the words: could be luck, P = 0.16. Beside the second: hardly luck, P = 0.0002."}
Deaths of every 100 patients with severe malaria, on quinine and on a relative of artemisinin. The trial of 1996 was made in Vietnam [@hien1996], that of 2005 in Bangladesh, India, Indonesia and Myanmar [@dondorp2005].
:::

In the trial of 1996 in Vietnam 13 of every 100 patients died on artemether, a relative of artemisinin, and 17 on quinine. That looks better. But the authors wrote that luck could make such a gap ($P = 0.16$, see [[p-value>]]). In 2005 a trial with 1,461 patients in four countries found the same direction, and now the gap was too wide for luck.

::: example ex:f9-12-lives (How many lives in a hundred?)
In 2005 there died $107/730 = 14.7$ of every 100 patients on artesunate and $164/731 = 22.4$ on quinine.

*Step 1.* The gap is $22.4 - 14.7 = 7.7$ lives in every 100 patients.

*Step 2.* Turn it round: $100/7.7 = 13$. For every 13 patients treated with the newer medicine and not with quinine, one more lived.

*Step 3.* In 1996 the gap was $17.0 - 12.7 = 4.3$. It was not small. But with 560 patients, chance gives a gap of this size too often to trust it.
:::

## A curve that falls

@fig:f9-12-vietnam-malaria shows what happened after 1991. What pushed the curve down? In 2015 a study by Corey Peak and others compared 20 provinces in the south over the years 1992 to 2010. Where the share of medicines with artemisinin rose by ten points, the number of cases was 29 percent lower. Bed nets and spraying showed no sure link in the same calculation [@peak2015].

::: figure fig:f9-12-vietnam-malaria {fig=f9-12-vietnam-malaria width=1 alt="A chart of malaria in Vietnam from 1990 to 2025 with a scale on which each step upwards is ten times more. Cases: a lone dot at 1,672,000 in 1991, then a line that falls from 274,910 in 2000 to 246 in 2025, with a small rise in 2010. Deaths: a lone dot at 4,650 in 1991, then dots from 142 in 2000 to 2 in 2025. Years with no deaths, 2019, 2021 and 2024, are marked at the foot."}
Malaria in Vietnam. The dots of 1991 are from [@thanh2010], the years from 2000 from the World Health Organization [@whogho2026malaria]. A scale of this kind has no place for zero, so the years with no deaths have a mark at the foot.
:::

But provinces drew no lots, and in those years roads, houses, clinics and forests changed as well. What is still argued is how much each part did.

::: lab lab:f9-12-malaria-curve (Read a falling curve) {kind=data data=vietnam-malaria minutes=30 hazard=0 people=none}
*Question.* Was the fall of malaria in Vietnam steady?

*Your prediction.* Before you open the table, write how many years you think it took from 2000 for the number of cases to halve.

*Work.* Open the file `vietnam-malaria.csv` in the data folder of this book. For each pair of years 2000 to 2005, 2005 to 2010, 2010 to 2015, 2015 to 2020 and 2020 to 2025, divide the second number of cases by the first. Then compare the column of all cases with that of confirmed cases.

*What you should see.* The five ratios are 0.31, 0.64, 0.35, 0.09 and 0.14. So the fall was slow after 2005 and fastest after 2015. In 2000 only 27 of 100 cases had been seen under a microscope or in a test. From 2021 on all of them were.

*What could be wrong.* If fewer people are counted as ill without a test, the number falls though nobody is healthier. For 2006 another source has 91,635 cases [@thanh2010], and this table has 74,766.
:::

In 2025 there were 246 cases. The country has set itself the goal to be free of malaria in 2030. The last cases are the hardest, for they are in forests and among people who are often on the move [@nguyentien2026].

::: check chk:f9-12-fast-returns
Why can a medicine clear the blood faster and still fail more patients in the end? Say it with the numbers of the trial of 1990.
:::

::: check chk:f9-12-p-of-sixteen
A newspaper writes about the trial of 1996: "New drug is no better than quinine." What is wrong with this headline?
:::
