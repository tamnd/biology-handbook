---
title: The contingency table
---

The goodness-of-fit test needed a share fixed before the data arrived. Many count questions give you no such share. You treat 50 animals with a drug and leave 50 untreated, then record for each one whether it lived or died. Now you have two groupings of the same 100 animals: which arm it was in, and whether it survived. The question is whether the two go together, whether survival depends on the treatment. No ratio is handed to you. You have to find the expectation inside the data.

The first step is to lay the counts out. A table with one grouping down the side and the other along the top, a count in each cell, is a contingency table. For the drug trial the side is the arm, treated or untreated, and the top is the outcome, lived or died.

::: definition def:f4-12-contingency-table (A contingency table)
A **contingency table** sorts a set of individuals by two groupings at once. One grouping labels the rows, the other labels the columns, and each cell holds the count of individuals with that pair of labels. The sum of a row or a column is a margin total, and the sum of all cells is the grand total. A table with two rows and two columns is a two by two table.
:::

@fig:f4-12-contingency-table lays the drug trial out. The four inner cells hold the counts, and the margins hold the row totals, the column totals and the grand total.

::: figure fig:f4-12-contingency-table {fig=f4-12-contingency-table width=0.9 alt="A two by two contingency table for a drug trial. The rows are treated and untreated, the columns are lived and died. The inner cells read: treated and lived forty-five, treated and died five, untreated and lived thirty, untreated and died twenty. A margin column on the right gives the row totals, fifty for treated and fifty for untreated. A margin row below gives the column totals, seventy-five lived and twenty-five died. The bottom right corner holds the grand total, one hundred. The treated row leans towards lived while the untreated row is more even, which the eye can see but cannot weigh."}
The drug trial as a two by two table. Rows are the treatment arm, columns are the outcome. The inner cells are the counts, the right column and bottom row are the margin totals, and the corner is the grand total of 100 animals.
:::

Read the table before you test it. In the treated row, 45 of 50 lived, a survival share of 0.90. In the untreated row, 30 of 50 lived, a share of 0.60. The two shares differ, which hints at a link. But a difference in shares is what you would sometimes see from chance even with no link at all, as a tossed coin gives runs of heads. The eye cannot tell a real link from a chance wobble. You need the expectation under no link, and then the chi-square statistic to weigh the gap.

Here is the idea that gives the expectation. If the treatment had no bearing on survival, then the survival share should be the same in both arms, and equal to the overall share. Across all 100 animals, 75 lived, a share of 0.75. Under no link, that 0.75 should hold in the treated arm and in the untreated arm alike. So the treated arm, with 50 animals, would be expected to show $0.75 \times 50 = 37.5$ survivors, and the untreated arm the same. The expected count in a cell is the overall share for its column, times the size of its row.

That rule has a tidy form. The overall share for a column is the column total divided by the grand total. Times the row total, the expected count in a cell is the row total times the column total, divided by the grand total.

::: definition def:f4-12-expected-count (The expected count under no link)
For a cell of a contingency table, the count expected if the two groupings are not linked is
$$ E = \frac{(\text{row total}) \times (\text{column total})}{\text{grand total}}. $$ {#eq:f4-12-expected}
Each row keeps its total and each column keeps its total, but the counts inside are spread so that every row shows the same shares. The gap between these expected counts and the observed counts is what the test weighs.
:::

::: example ex:f4-12-expected (The expected counts for the drug trial)
The drug trial has row totals 50 and 50, column totals 75 lived and 25 died, and a grand total of 100. The expected count for treated and lived is
$$ E = \frac{50 \times 75}{100} = 37.5. $$
The other cells follow the same way: treated and died, $50 \times 25 / 100 = 12.5$; untreated and lived, $50 \times 75 / 100 = 37.5$; untreated and died, $50 \times 25 / 100 = 12.5$. The four expected counts keep both margins: the rows still total 50 and 50, the columns still total 75 and 25. Note that an expected count need not be a whole number, though every observed count is.
:::

The observed counts are 45, 5, 30, 20. The expected counts under no link are 37.5, 12.5, 37.5, 12.5. The treated arm shows more survivors than no link would give, and the untreated arm fewer. Whether those gaps are larger than chance would make is the job of the next section, which runs the chi-square statistic across the table.

::: check chk:f4-12-expected
A table records 60 male and 40 female insects, each either winged or wingless. Across all 100 insects, 70 are winged. Under no link between sex and wing form, how many winged males would you expect? Use the row total for males, the column total for winged, and the grand total.
:::

A contingency table turns a question about a link into a set of observed counts and a set of expected counts, the expected ones built from the margins under no link. That is the same observed-against-expected comparison the goodness-of-fit test made, now with the expectation drawn from the data. The statistic that weighs the gap is the one you already have.
