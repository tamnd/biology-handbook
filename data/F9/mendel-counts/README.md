# The counts of Mendel, class by class

The file `extract/mendel-counts.csv` has one row for each class of each table in the paper of 1866 on peas. The rows with the same name in the column `table` belong together. For such a set of rows, n is the sum of `observed`, k is the number of rows, and the expected count of a class is n times `chance`.

The column `group` puts the tables together as Fisher did in 1936. The table `two-seeds` has the group `extra`, because he did not put it into his total. The seeds of this table were sown, and their plants are counted in `two-plants`.

- Run `python3 fetch.py` to write the file, `python3 fetch.py --check` to check it, and `python3 fetch.py --sum` for the chi-square of each table.
- The first ten plants of the first two experiments are in the paper as examples of how far single plants go from 3 to 1. Their seeds are counted again in the two large tables. Fisher put these twenty plants into his total as a group of its own.
