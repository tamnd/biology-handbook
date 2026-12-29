---
title: What was left in the tube
---

Back to the beaker. The fluid is an extract of type III cells, and it changes living R cells into S cells of type III. Everything that a cell contains may be in it: proteins, sugars, fats, two kinds of nucleic acid. One of them does the work. How do you find out which?

You could try to purify the active substance and then ask what it is. You could also go the other way: destroy one kind of molecule after the other, and watch when the activity dies. Avery, MacLeod and McCarty did both, over years, at the hospital of the Rockefeller Institute [@avery1944].

Think of a lamp that stopped working when you sent in a mouse that eats only cables. You learn that the lamp needs a cable, though you never saw one. Enzymes are such mice. An enzyme is specific, as Volume M1 showed: it fits one kind of bond in one kind of molecule and leaves the rest in peace.

::: definition def:g2-01-nuclease (Nuclease) {lean="none: a term of biochemistry"}
A **nuclease** is an enzyme that cuts the chain of a nucleic acid. A *deoxyribonuclease* (DNase) cuts DNA, and a *ribonuclease* (RNase) cuts RNA.
:::

## First clean, then ask

The purification removed the bulk of the proteins and the sugars of the coat, and at the end came the alcohol. The threads that wound themselves round the rod were dissolved again and tested.

They behaved like DNA. The tests for protein stayed negative. The colour test for DNA was strong. The solution was thick and had a silky sheen when stirred, as solutions of long thin molecules have. It took up ultraviolet light most strongly at a wavelength of \qty{260}{nm}, as nucleic acids do. In a fast centrifuge everything moved as one sharp boundary, and the activity moved with it.

And a little of it went a long way.

::: example ex:g2-01-how-little (How little is enough, and why that does not end the matter)
In one series the purified substance worked in 4 of 4 tubes down to 0.01 µg. At 0.003 µg it still worked in 2 of 4 tubes, and at 0.001 µg in none. Four tubes without it stayed unchanged.

*How many molecules are 0.003 µg?* The paper gives a molecular mass of the order of 500,000. So there are
$$ \frac{\qty{3e-9}{g}}{\qty{5e5}{g/mol}} \times \const{N_A} = 3.6 \times 10^{9} $$
molecules in the tube, nearly four thousand million.

*Now play the doubter.* Suppose that one part in a thousand of the sample is protein, with a molecular mass of 50,000. No chemical test of that time would have found it. That protein still has
$$ \frac{\qty{3e-12}{g}}{\qty{5e4}{g/mol}} \times \const{N_A} = 3.6 \times 10^{7} $$
molecules, 36 million in one tube. So purity by itself, however good, cannot settle the question. (The one part in a thousand is made up. It is there to show the size of the problem.)
:::

This is why the enzymes were needed. They do not ask how clean the sample is. They ask what happens when one kind of molecule goes.

## Which enzymes left it, and which destroyed it

::: compare cmp:g2-01-enzymes (What the enzymes did to the activity)
| | What it cuts | Activity afterwards |
| --- | --- | --- |
| Trypsin and chymotrypsin | proteins | stays |
| Ribonuclease | RNA | stays |
| Phosphatase preparations from rabbit bone and pig kidney | single phosphate groups, and not the DNA chain | stays |
| Preparation from the gut lining of a dog | DNA, among other things | gone |
| Fresh serum of dog or rabbit | DNA, among other things | gone |
| Extract of pneumococci that dissolved themselves | DNA, among other things | gone |
:::

Read the table from the top. Take the protein away, and the activity stays. Take the RNA away, and it stays. It goes only with preparations that can split DNA. The authors had checked each of these on DNA from another source, and it was the same list.

You will see the weak spot. The preparations in the lower half are crude. Dog serum holds hundreds of proteins, and "among other things" is a large hole in an argument. One of the other things could be the true killer of the activity.

The authors saw it too, and they found a test that goes round it: they used heat.

## Two sera that die at different temperatures

An enzyme that is heated loses its fold and stops working, and each has its own temperature for that. Now take the serum of a dog and the serum of a rabbit, warm portions of them for half an hour, let them cool, and ask three questions of each portion. Does it still split DNA? Does it still destroy the activity? And does it still split a fat-like ester, a job that another enzyme in the serum does? @fig:g2-01-serum-heat gives the answers.

::: figure fig:g2-01-serum-heat {fig=g2-01-serum-heat width=1 alt="Two panels, dog serum on the left and rabbit serum on the right. Each has three rows of cells for three states of the serum: fresh, heated to 60 degrees, heated to 65 degrees for the rabbit. The columns ask: does it split DNA, does it destroy the activity, does it split an ester. Dog serum: fresh yes, yes, yes; heated to 60 degrees no, no, yes. Rabbit serum: fresh yes, yes, yes; 60 degrees yes but slower, yes, almost none; 65 degrees no, no, not told. The first two columns agree in every row, and the third goes its own way."}
What heated serum can still do. The first two columns go together in each row. The third column goes its own way, so the enzyme that splits esters is not the one that ends the activity. A drawing of the results in the text of 1944.
:::

::: evidence ev:g2-01-serum-heat (The killer of the activity is the splitter of DNA)
*Question.* Is it the DNA-splitting enzyme in the serum that destroys the activity, or something else in it?

*Method.* Portions of dog and rabbit serum were heated for 30 minutes to 60 or 65 °C, cooled, and mixed with the transforming substance. The same sera were tested on known DNA.

*Control.* Tubes without serum, in which the substance worked every time.

*Result.* Dog serum lost both powers at 60 °C. Rabbit serum still had both at 60 °C, though it split DNA more slowly, and lost both at 65 °C. The enzyme that splits esters behaved the other way round: at 60 °C it nearly died in the rabbit serum and lived on in the dog serum. Fluoride, which stops the splitting of DNA, also protected the activity [@avery1944].

*Rules out.* That the ester-splitting enzyme does it. Any other culprit would need to die at the same two temperatures and suffer from fluoride as well.

*Open.* A culprit that always travels with the DNA-splitting enzyme.
:::

Do you see the strength of this? It is not one result, it is a pattern. Two things that rise and fall together in two animals, at two temperatures and with one poison are probably one thing.

::: pitfall pit:g2-01-dead-enzyme (An enzyme that does nothing may be dead)
"Trypsin did not destroy the activity" counts only if the trypsin was at work in that tube. So such a test needs a [[positive-control>]]: the same enzyme, under the same conditions, on something that it must cut. The paper could not use pepsin for a reason of this kind. Pepsin works only in acid, and in acid the activity dies by itself.
:::

## A careful last page

What did the three authors conclude? Read their own words: "The evidence presented supports the belief that a nucleic acid of the desoxyribose type is the fundamental unit of the transforming principle of Pneumococcus Type III" [@avery1944]. *Supports the belief*, and only for one trait of one bacterium.

A page earlier stands the doubt, put more sharply than most critics put it. Perhaps, they write, the activity does not belong to the nucleic acid at all. It could be "due to minute amounts of some other substance adsorbed to it or so intimately associated with it as to escape detection."

The doubt had weight because of what people believed about the two substances. Proteins have twenty kinds of building block, and they do nearly everything in a cell. DNA has four, and many chemists took it for a dull repeat of the same four. Volume F9 tells that story, and who argued with whom. The authors drew the bold consequence themselves, in a sentence with an *if*. If the results are confirmed, "nucleic acids must be regarded as possessing biological specificity the chemical basis of which is as yet undetermined."

Two years later McCarty and Avery closed the largest hole. They had purified the deoxyribonuclease. Extremely small amounts of it ended the activity, completely and for good [@mccarty1946]. A trace of protein in the sample was still possible. But now that protein had to be destroyed by an enzyme that cuts DNA.

::: check chk:g2-01-rnase-too
Suppose that ribonuclease had destroyed the activity and deoxyribonuclease had not. What would you conclude, and which control would you ask for first?
:::

::: check chk:g2-01-one-temperature
Imagine that only dog serum had been tested, fresh and at 60 °C. Which conclusion would be weaker, and why does the rabbit serum help?
:::

::: check chk:g2-01-whose-doubt
Name one doubt that the paper of 1944 leaves, and say whether the work of 1946 removes it.
:::
