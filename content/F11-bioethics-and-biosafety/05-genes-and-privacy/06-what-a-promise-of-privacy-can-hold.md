---
title: What a promise of privacy can hold
---

On 16 February 2000 a woman in Iceland, Ragnhildur Guðmundsdóttir, wrote a letter about her dead father. A law of 1998 let the health records of the country go into one large database, unless a person said no. Her father could not say no any more. She said it for him, and the office refused.

She went to court, and on 27 November 2003 the Supreme Court of Iceland agreed with her. It let her speak for herself and not for her father: from the data on him one could infer things about his inherited features "which could also apply to herself". The court also looked at the promise that no person in the database could be recognised. The law, it found, did not make sure of that [@iceland2003].

So a promise was tested by one question: *what makes it true?*

## When the owner changes

Volume F12 tells of a company for home DNA tests that went bankrupt in March 2025, two years after strangers had seen the profiles of almost 7 million of its customers [@opc2025breach].

A bankrupt company sells what it owns, and this one owned above all data. On 27 June 2025 a court in the United States approved the sale to a research institute without profit, led by a founder of the company, for 305 million dollars. Five states still objected at the end: customers had given their data to one owner, and nobody had asked them about the next. The judge answered that the customers would probably have about the same protection as before. A letter reminded them that they could delete their data [@medtech2025ttam].

Both sides had a point. The promise lived on, on paper. But somebody makes a promise, and that somebody was gone.

## How long is "always"?

A biobank keeps data for decades. Suppose that a careful keeper has a chance of only 1 in 100 each year that something goes wrong: a theft, a mistake, a sale, a new law. The number is invented, and the years are independent.

::: example ex:f11-05-thirty-years (Thirty careful years)
The chance that nothing goes wrong in thirty years is
$$ (1 - 0.01)^{30} = 0.74. $$
So in about one of four such biobanks something goes wrong before the thirty years are over.
:::

It is the same product rule as in @eq:f11-05-product. There it made a match rare. Here it makes a fault likely, because a promise has to hold in every year.

No later decision can call back a genome once somebody else has a copy. So privacy depends on what is decided before the data leave.

## Promises that can be kept

@cmp:f11-05-promises puts three common sentences beside sentences that somebody can keep.

::: compare cmp:f11-05-promises (Three promises, before and after)
| | Why it cannot be kept | What can be kept |
| --- | --- | --- |
| "Your data are anonymous." | nobody knows what other lists will exist in ten years | "We delete your name. You could still be recognised, for example through relatives who are in other lists." |
| "Your data will never be passed on." | the keeper can be sold, closed or ordered by a court | "If another body takes over the data, we write to you first, and you can have them deleted." |
| "You can leave the study at any time." | copies that others have made, and results in print, stay | "When you leave, we delete what we hold, and we ask those who have a copy to do the same." |
:::

Each sentence on the right names an act that somebody can check.

## The sentence of the wristbands

Go back to *Lamps by the marsh*. The invented plan says: "The data of the wristbands are put on the web without names." Here is a version that the team could keep:

> We keep the data of your wristband for ten years on a computer of the university. In print we show only the means of groups of at least ten people. In a village your nights could be recognised by somebody who knows you, so we do not put them on the web. You can have your data deleted until the results are printed. If the university is asked to give the data to somebody else, it asks you first.

Other researchers lose something, because they have to write a letter. The baker sleeps better. Whether this trade is right is a judgement, and the research ethics committee will ask for its reasons.

::: check chk:f11-05-iceland-herself
The court in Iceland did not let the daughter speak for her dead father. On which ground did she win?
:::

::: check chk:f11-05-who-can-check
"We take your privacy seriously." Which act does this sentence name that somebody could check?
:::
