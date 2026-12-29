# Influenza in a boarding school, 1978

Fourteen days of an outbreak of influenza in a boarding school in England, 22 January to 4 February 1978. The columns of `extract/school-influenza-1978.csv` are the date, the boys in bed on that day, and the boys in convalescence on that day.

**The numbers were read from a graph.** The first report, a note in the British Medical Journal of 1978, printed the two counts as a graph and not as a table. The help page of the R package says that the exact numbers therefore vary with the source. A difference of a few boys between two books is not an error of one of them.

- The school had 763 boys, and 512 of them became ill. These two numbers are from the text of the first report, as the help page of the package and two later papers give them.
- A boy is counted on each day that he was in bed. The column adds to 1,559 bed days, so its sum is not the number of boys who fell ill.
- "In bed" is not the same as "infectious".
