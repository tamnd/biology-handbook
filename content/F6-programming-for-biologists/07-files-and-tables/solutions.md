---
title: Solutions
---

## Are you ready?

::: answer chk:f6-07-ready
1. The error. When it is not `nil`, the value beside it is no answer.
2. The zero value of the kind of value that the map holds: 0 for numbers and an empty text for texts. The form `v, ok := m[k]` tells you that the name is not there.
3. The mean is 3,500 g. With a fourth value of 0 it is 10,500 / 4 = 2,625 g.
4. Some members of the population have a better chance to get into the sample than others, so the sample tends to miss the truth in one direction.
:::

## Check yourself

::: answer chk:f6-07-lines-and-rows
The lines that begin with `2:` and `3:` are gone. The last line still says `345 lines`, because the count does not depend on `show`.
:::

::: answer chk:f6-07-which-column
Number 13. It gives the right mean for this file. But it is wrong for each row in which the stage has no comma, and the header puts the mass in place 12.
:::

::: answer chk:f6-07-tidy-or-not
No. The kind of bird is a variable, and here its values stand in the header. The long table has the columns `site`, `species` and `count`, and three rows for each site.
:::

::: answer chk:f6-07-empty-text
The line is `0 strconv.ParseFloat: parsing "": invalid syntax`. The first mean becomes 10,800 / 5 = 2,160 g, and the second stays 3,600 g, because three birds are measured as before.
:::

::: answer chk:f6-07-one-bad-row
A penguin that is not complete, and the error `flipper length is "NA"`. The function leaves at the first cell that fails and never looks at the mass. For the second row the error is `species is "Gentoo"`, because this short text is not one of the three spellings in the map.
:::

::: answer chk:f6-07-one-line
`sum[bird.species] += bird.mass` becomes `sum[bird.species] += bird.flipper`. The numbers are lengths in mm now, near the 195 mm of the bird in the opening picture. The run gives 190.0, 195.8 and 217.2.
:::

## Recall

::: answer chk:f6-07-recall
1. It finds breaks of the rules of the language, such as a missing quotation mark. It cannot find a false statement or a wrong formula.
2. 0, 1, 2 and 3: four values.
3. Nothing. Look at the error and do not use the number.
4. The number 4. The program stops with a message about an index out of range.
5. The value that the function gives for a case that you did by hand, and that value.
6. The points of the group with the larger standard deviation lie farther from the common mean.
7. The plant, if the plant got the treatment. The four leaves are four looks at one unit.
:::

## Problems

::: answer exr:f6-07-count-the-cells
1. Three cells, four pieces. 2. Four cells, four pieces, and the last is empty. 3. Three cells, five pieces.
:::

::: solution exr:f6-07-count-the-cells
A cut gives one piece more than there are commas. The reader counts only the commas outside the quotation marks: 2, 3 and 2. In line 2 nothing stands after the last comma, and this is a cell with an empty text.
:::

::: answer exr:f6-07-zero-or-hole
1. `0`. 2. `NA`. 3. `NA`. 4. `0`. 5. `NA`.
:::

::: solution exr:f6-07-zero-or-hole
In 1 and 4 somebody looked and found none. In 2 and 5 there may have been eggs or moths, and nobody knows how many. The third case needs the word of explanation. The plant has no height on day 9 because it is dead, and this is a result. Write NA for the height and add a column `alive` with yes or no, or the mean height of a poor treatment will look too good.
:::

::: answer exr:f6-07-the-word-nan
```text file=examples/F6/c07nan/session.txt region=run
$ go run . | tail -2
NaN <nil>
NaN NaN
```
:::

::: solution exr:f6-07-the-word-nan
The error is `<nil>`, so the program counts the cell as a measured bird and adds it to the sum. From then on the sum is NaN, and so are both means. A rule about the size catches it, such as rule 5 of the lab: `NaN` lies between no limits.
:::

::: answer exr:f6-07-close-the-account
Find the lost row. The table has 1,200 rows, and 1,164 + 35 = 1,199.
:::

::: solution exr:f6-07-close-the-account
Each row must be kept or noted. One row is neither, so somewhere the program drops a row without a note. A `continue` with no note beside it does that. Do not use the result before you know which row it is.
:::

::: answer exr:f6-07-size-of-a-table
About 154 letters in a line, and about 154 MB for a million rows.
:::

::: solution exr:f6-07-size-of-a-table
53,098 / 345 = 153.9 letters, with the sign that ends the line. A million lines hold about 154 million letters, and one letter takes one byte, so the file has about 154 MB.
:::

::: answer exr:f6-07-make-it-tidy
`pond,species,time,count`, with 2 × 2 × 2 = 8 rows.
:::

::: solution exr:f6-07-make-it-tidy
The old header holds two variables in each name: the kind of bird and the time. The rows of the north pond are `North,ducks,m,12`, `North,ducks,e,7`, `North,coots,m,3` and `North,coots,e,5`. The south pond has four rows of the same form, with the counts 0, 4, NA and 2. The 0 and the NA stay what they were.
:::

::: answer exr:f6-07-zero-by-species
3,676.3 g for the Adélie and 5,035.1 g for the gentoo penguins.
:::

::: solution exr:f6-07-zero-by-species
The sum of the masses stays the same, and it is shared among one bird more. Adélie: 3,700.66 × 151 / 152 = 3,676.31 g. Gentoo: 5,076.02 × 123 / 124 = 5,035.08 g. The gentoos lose more because their mean is larger and their group is smaller.
:::

::: answer exr:f6-07-mean-of-means
1. 4,169.9 g. 2. Each mean must count as often as it has birds: 4,201.8 g.
:::

::: solution exr:f6-07-mean-of-means
(3,700.7 + 3,733.1 + 5,076.0) / 3 = 4,169.9 g. In this sum one chinstrap counts more than two Adélies, because 68 birds have the same say as 151. Turn each mean back into a sum: 3,700.7 × 151 = 558,805.7 g, 3,733.1 × 68 = 253,850.8 g and 5,076.0 × 123 = 624,348.0 g. Together this is 1,437,004.5 g, and divided by 342 birds it is 4,201.8 g.
:::

::: answer exr:f6-07-the-empty-copy
`os.Create`. It must be `os.Open`.
:::

::: solution exr:f6-07-the-empty-copy
`os.Create` empties a file that is there already. The reader then finds an empty file, which is a table with 0 rows and no error. The student had made a copy first, so nothing is lost. Keep the raw file where your programs do not write.
:::

::: answer exr:f6-07-faults-that-pass
1. It caught lines 4 and 6. Lines 3, 5, 7 and 9 passed. 2. The table has no chinstrap penguin, and a map gives 0 for a name that it does not have. 3. The twin in line 9.
:::

::: solution exr:f6-07-faults-that-pass
The faults that passed are numbers. One zero too many pulls the Adélie mean to 20,625 g, which shows at once. The word `NaN` makes the whole gentoo mean `NaN`, and it hides the -999 beside it. Rule 5 needs wide limits that do not come from the same table, for example from 1,000 to 10,000 g:

```go file=examples/F6/c07sol2/read.go region=check
if !(bird.flipper >= 100 && bird.flipper <= 300) {
    return bird, fmt.Errorf("flipper of %v mm", bird.flipper)
}
if !(bird.mass >= 1000 && bird.mass <= 10000) {
    return bird, fmt.Errorf("mass of %v g", bird.mass)
}
```

The sign `!` turns the comparison round: leave the bird out if it is not true that its mass lies between the limits. This catches `NaN` too, because each comparison with `NaN` is false. Now the lines 2, 8 and 9 stay, and the raw table still gives 342 kept and 2 left out. Is line 9 the bird of line 8 typed twice, or another bird of the same size? No rule about numbers can tell. The table needs a column that names the bird.
:::

::: answer exr:f6-07-species-and-sex
1. One text from the species and the sex, such as `"Adelie MALE"`. 2. 333 birds. 3. In the chinstrap penguins.
:::

::: solution exr:f6-07-species-and-sex
A map takes one name for each value, and a text joined with `+` is one name: `species + " " + sex`. The numbers add up to 73 + 73 + 34 + 34 + 58 + 61 = 333. Of the other 11 birds, 9 have a mass and no sex, and 2 have neither. The males are heavier by 4,043.5 - 3,368.8 = 674.7 g in the Adélie, 411.8 g in the chinstrap and 805.1 g in the gentoo penguins.
:::

::: answer exr:f6-07-sorting-dates
1. `1/12/2009`, `16/11/2007`, `9/11/2007`: the days in the wrong order. 2. The largest part stands first and each part has a fixed width.
:::

::: solution exr:f6-07-sorting-dates
The sign `/` stands before the digits in the table of signs, so `1/` comes before `16`, and `16` comes before `9`. The result is 2009, 2007, 2007. With the year first, a comparison from the left compares years, then months, then days. Two digits keep each part at its place: without them, `2007-9-1` would come after `2007-11-1`. RFC 3339 writes this form down [@rfc3339].
:::

::: answer exr:f6-07-large-sample
The claim is wrong. The size of the rest does not matter, and the reason for the holes does.
:::

::: solution exr:f6-07-large-sample
If a cable was loose at a tray that was chosen by chance, the 60 plants are like the others, and the mean of the 340 is fair. If the sensor sees nothing below 5 mm, the 60 are the smallest seedlings, and the mean of the rest is too high. The report must say why the readings are missing.
:::

::: answer exr:f6-07-count-the-holes
The column `Comments`, with 290 holes. This is no fault: there was nothing to remark.
:::

::: hint exr:f6-07-count-the-holes
Make a slice of whole numbers with one place for each column: `make([]int, len(rows[0]))`. A loop inside a loop goes through all cells, and the number `i` of the cell is also the place in your slice. One such program is `c07sol4` in the files of this handbook.
:::

::: answer exr:f6-07-your-own-table
Yours. The kept rows and the notes must add up to the 20 rows that you wrote.
:::

::: hint exr:f6-07-your-own-table
Ask first what one observation is: one leaf on one day, one reading of one thermometer, one look at the feeder. That is your row. Write the unit into the name of the column. The README says who measured, with what, how exactly, and what NA stands for.
:::
