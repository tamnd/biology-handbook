# Energy budgets of two lakes and one spring

The energy of each step of the food chain in Cedar Bog Lake (Minnesota) and Lake Mendota (Wisconsin), after Lindeman (1942), and in Silver Springs (Florida), after Odum (1957).

- `extract/lakes.csv`: calories for each square centimetre and year. In these numbers the "production" of a step includes what it burned, what was eaten and what decayed. The values for Lake Mendota came to Lindeman from earlier work of Chancey Juday; Lindeman called the value of its plants probably too high.
- `extract/spring.csv`: kilocalories for each square metre and year. `taken_in` is heat plus built, so food that an animal ate and did not digest is not in it. `dry_mass` is in grams for each square metre.
- `extract/efficiency.csv`: the efficiency of each step in percent. For the lakes it is the ratio that Lindeman printed. For the spring it is built divided by built of the step below, worked out from `spring.csv`. The two are not the same measure.

The scan of the paper of 1957 is hard to read in places. One printed ratio of it (45 percent) does not fit the numbers beside it, which give 4.5 percent, and the numbers were used.
