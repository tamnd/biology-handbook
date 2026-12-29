---
title: A cousin you never met
---

On 24 April 2018 the police in California arrested a man for a series of violent crimes that were decades old. They had come to him through distant relatives, whose DNA data stood on a website where people look for their family [@guerrini2018].

None of those relatives was suspected of anything. How can their tests say something about a person who never took one?

## Count the share

@fig:f11-05-cousins is a family tree with the usual signs: a square for a man, a circle for a woman, a diamond where the sex does not matter ([[pedigree>]]). One person takes a test. The dots stand for the parts of that person's genome.

::: figure fig:f11-05-cousins {fig=f11-05-cousins width=1 alt="A family tree of four generations. At the bottom left stands a circle with the word you and 32 dots. Beside it is a sister with 16 dots, and above them the father and the mother with 16 each. The aunt has 8 dots, and her child, the first cousin, 4. Above, two grandparents have 8 each, and the grandmother's brother, the great-uncle, 4. At the top two great-grandparents have 4 each. The great-uncle's child, the mother's cousin, has 2, and his grandchild, the second cousin, 1."}
One person takes a test, and the whole tree gets dots. You have 32, and each relative has as many as they share with you by descent, on average. The second cousin at the far right has one, and people who married in have none.
:::

You got half of your genome from each parent. So your parent carries 16 of your 32 dots, and that share is exact. Each further step hands on half again, now by chance, so the other numbers are means.

The rule from Volume E1 does the counting ([[relatedness>]]). For each ancestor whom two people have in common, count the steps up and down again. Take 1/2 for each step, multiply, and add up over the ancestors.

::: example ex:f11-05-second-cousin (Two people who never met)
You and your second cousin have one pair of great-grandparents in common. Three steps lead up to each of the two, and three lead down again:
$$ 2 \times (1/2)^{6} = 0.03125. $$
This is 1/32, the one dot in the figure. Of three thousand million places that is more than 90 million.
:::

| Relative of the person who took the test | Steps, and shared ancestors | Share on average |
| --- | --- | --- |
| parent, child | 1 step, direct | 1/2, exact |
| full sister or brother | 2 steps, 2 ancestors | 1/2 |
| aunt, uncle | 3 steps, 2 ancestors | 1/4 |
| great-uncle, first cousin | 4 steps, 2 ancestors | 1/8 |
| cousin of a parent | 5 steps, 2 ancestors | 1/16 |
| second cousin | 6 steps, 2 ancestors | 1/32 |

A person has many distant cousins, so a list does not need to hold everybody. Volume F12 tells the result of 2018: in a database of 1.28 million people, about 60 of 100 searches for a person of European descent would find a third cousin or somebody closer [@erlich2018].

## Who gave consent?

The person who took the test said yes to the website. The cousin said nothing, since nobody had asked. Is there a wrong in this, and to whom?

*For the search.* Families have waited for decades, and the same method can clear a person who has done nothing. In May 2018 Christi Guerrini and three co-workers asked 1,587 adults in the United States on the internet. Of these, 79 percent supported police searches of websites that identify relatives. For violent crimes it was 80 percent, and for crimes without violence 39 percent [@guerrini2018]. The strongest reason on this side is that a grave harm to one person weighs more than a small loss of privacy for many. Its hardest problem is who draws the line, and where.

*Against it, or against it without a law.* The same authors note that the relatives have not consented. They also report that a man in Oregon was wrongly suspected after such a search, and later cleared [@guerrini2018]. The strongest reason here is that nobody can take back what a cousin has given away, so a judge or a law must guard it. The hardest problem is that some crimes will stay unsolved.

The people of the survey came from a website for small paid jobs, and we could not read the exact words of its questions. Experts do not agree either. In a study of 2025, 27 of 31 experts opposed a search of a database whose own terms forbid it. But 19 of 31 opposed a rule that a court must allow each search first [@guerrini2025].

## Rules, so far

::: compare cmp:f11-05-rules-for-the-police (DNA and the police in three places)
| | What the rule says | What became of it |
| --- | --- | --- |
| Montana, 2021 | a law: a search of such a database needs a warrant of a court [@guerrini2025] | in force |
| Sweden | one case solved with the method in 2020; then the data protection authority stopped it, because no law allowed it [@tuazon2025] | a law since July 2025, for the gravest crimes |
| Kuwait, 2015 | a law: DNA of all citizens, residents and visitors for a state database, with prison for those who refuse [@hrw2017kuwait] | struck down by the Constitutional Court on 5 October 2017 |
:::

Kuwait shows the outer edge. The court found that the law broke the protection of personal freedom in the constitution [@hrw2017kuwait].

*Still open:* what a person who uploads a result may decide for a cousin. One view treats the data like a family letter, which the owner may show. Another treats it like a house with several owners, where one of them cannot sell the whole.

::: check chk:f11-05-aunt-share
Your aunt takes a test. Which share of *your* genome does her result tell about, on average? And which share of the genome of her own child?
:::

::: check chk:f11-05-exact-or-mean
Why is the share 1/2 exact between parent and child, and only a mean between two sisters?
:::
