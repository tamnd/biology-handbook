---
title: What a rule does not see
---

Each eye has a blind spot. In October 2024 the World Medical Association met in Helsinki, sixty years after the first version, and changed its text once more. The people in a study are now called "participants". And a new sentence would have surprised many readers in 1964: leaving a group out can also do harm [@wma2024, paragraph 20].

## Paid here, done there

A firm in one country pays, and the study is done in another, where there are more patients, or lower costs, or fewer other choices for the people. Such a study can be good for all, or it can load the risk on the poor. The rules of one country end at its border. So the international guidelines of 2016 ask for two readings: one in the country that pays, and one in the place where the study is done [@cioms2016, guideline 23]. The study should answer a need of the people there, and a treatment that works should come to them [@cioms2016, guideline 2]. Who checks this five years later, when the team has left?

## People who are not in the room

For a long time "protect them" meant "leave them out". In 1977 the office for medicines of the United States advised to keep women who could become pregnant out of early trials. In 1993 a law turned this round for trials that public money pays for. Yet in 2001 an office of the Congress looked at early trials, and 22 of 100 participants were women [@liu2016women]. Little was known about women, who took the medicines all the same.

It is the same with age. Of 623 large trials between 1965 and 2015, 33 of 100 had an upper limit for age [@vanmarum2020]. And it is the same with ancestry. In June 2021, 86.3 of 100 people in the large studies that compare genomes were of European ancestry, and 1.1 of 100 were of African ancestry [@fatumo2022].

The rule has now turned. The Declaration of 2024 asks a team to weigh the harm of leaving a group out against the harm of taking it in [@wma2024, paragraph 20].

## A form and a talk

The consent of 1947 was meant to be an act between people. Today it is often a file. The forms of 798 trials that public money of the United States had paid for had a mean length of 5,139 words, and the text needed twelve years of school [@mirza2024].

Do people understand what they sign? Nguyen Thanh Tam and co-workers put together 103 studies that had asked [@tam2015consent]. @fig:f11-03-what-was-understood shows a part of the answer.

::: figure fig:f11-03-what-was-understood {fig=f11-03-what-was-understood width=1 alt="Seven bars, of 100 participants. Free to leave: 75.8. Nature of the study: 74.7. Purpose: 69.6. Risks: 67.0. Can name one risk: 54.9. Placebo: 53.3. Chance decides the group: 52.1. A dashed line at 100: what the form promises."}
What participants had understood, as a mean of many studies. The gap to the dashed line is what a signature does not show. Data from [@tam2015consent].
:::

About half did not know that chance would decide their treatment. The numbers had not grown better in thirty years [@tam2015consent]. But a review of 54 attempts found that a longer talk, and a better form, raised understanding [@nishimura2013]. So a plain instrument works: a person who has time.

Think of the 60 adults of *Lamps by the marsh*. If they understand as much as those people, $60 \times 0.242 = 14.5$, so 14 or 15 of them do not know that they are free to leave. A talk of ten minutes with each takes $60 \times 10 = 600$ minutes, or ten hours of work.

A rule can demand a signature, for a signature can be checked. It is hard to demand a good talk. A rule sees what leaves a trace on paper.

## A record can look back at us

One blind spot is getting smaller, since everybody can read the registers. ClinicalTrials.gov in the United States is a large one.

::: lab lab:f11-03-trials-that-stopped (Trials that stopped) {kind=data data=stopped-trials minutes=60}
*Question.* Who takes part in studies, and why do some studies stop early?

*Your prediction.* Of 20 studies that stopped, how many stopped because the treatment was found to work or not to work?

*Work.* The file `data/F11/stopped-trials/extract/stopped-trials.csv` holds 40 registered studies: 20 that ran to the end and 20 that were stopped. The file `CITATION.md` tells the rule by which they were drawn.

1. Count the studies in each group of the column `reason_group`.
2. Find the median of the column `participants`, for the 20 completed and for the 20 stopped studies.
3. Take the studies with numbers for women and men, and add up both columns.
4. Leave out the four largest studies and add up again.
5. How many studies have an upper limit for age?
6. In how many studies does `first_sent_to_register` lie after `start`?

*What you should see.* Seven of the 20 were stopped because too few people took part, and five for money or a change of plan. In four the record gives no clear reason. No record says that the treatment was found to work or not to work. The median is 38.5 participants for the completed studies and 18.5 for the stopped ones. Women are 65 of 100 participants, but without the four largest studies 55 of 100. Ten studies have an upper limit for age. Eight were sent to the register after the start.

*What could be wrong.* Forty studies are few, and the list holds only studies with results in the register. Some illnesses are more common in one sex, so the share of women does not show if the choice was fair. Judge no study from its record: a late entry can be a slip of an office, and a stop can be the honest thing to do.
:::

A study that ends too small has asked people to carry a risk for an answer that never came. So a good committee asks before the start: how will you find enough people?

::: check chk:f11-03-two-readings
A study is paid in one country and done in another. Say for each of the two committees one thing that it can see better than the other.
:::

::: check chk:f11-03-left-out
"We leave out people above 65, to protect them." Give one good reason for this sentence and one harm that it can do.
:::
