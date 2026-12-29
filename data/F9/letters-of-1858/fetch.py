"""Write the extract for the data lab of F9, Chapter 5: nine letters that speak of the paper which Wallace sent to
Darwin in 1858, and what each of them says about the day when it came.

The rows were typed from the pages of the Darwin Correspondence Project (University of Cambridge). They hold facts and
our own short words, and no text of the letters. The columns:

- `letter`: the number of the letter at the project, as in DCP-LETT-2285.
- `writer`, `reader`: who wrote it and to whom.
- `date_on_letter`: what the writer put on the page as a date, with nothing added.
- `date_of_editors`: the date that the editors give. Square brackets, as they use them, hold what they added.
- `ground`: what the editors use for the part in brackets, or "none needed".
- `on_the_paper`: what the letter says about the paper of Wallace, in our words.
- `day_of_arrival`: "yes" when the letter speaks of the day when the paper came to Darwin, otherwise "no".

Run: python fetch.py           writes extract/letters-of-1858.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The pages were read on 2026-12-29.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "letters-of-1858.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["letter", "writer", "reader", "date_on_letter", "date_of_editors", "ground", "on_the_paper", "day_of_arrival"]
CD, CL, JH, AW = "Charles Darwin", "Charles Lyell", "Joseph Hooker", "Alfred Russel Wallace"
TABLE = [
    (2285, CD, CL, "18th", "18 [June 1858]", "a note on the letter",
     "Wallace has sent the paper today and asks that Lyell sees it", "yes"),
    (2294, CD, CL, "Friday", "[25 June 1858]", "a note on the letter; the days when the baby was ill",
     "all of it stands in the sketch of 1844; may Darwin publish now with honour?", "no"),
    (2295, CD, CL, "26th", "26 [June 1858]", "it goes on from the letter before",
     "it is hard to lose the claim of many years, but is it fair to print now?", "no"),
    (2297, CD, JH, "Tuesday", "[29 June 1858]", "a note on the letter; the death of the baby",
     "the baby died yesterday; Darwin cannot think of the paper now", "no"),
    (2298, CD, JH, "Tuesday night", "[29 June 1858]", "a note on the letter; the letter before",
     "he sends Wallace's paper and his own pages to Hooker", "no"),
    (2299, f"{JH} and {CL}", "Linnean Society", "June 30th, 1858", "30 June 1858", "none needed",
     "it was written at Ternate in February 1858 and sent to Darwin for Lyell", "no"),
    (2306, CD, JH, "13th", "13 [July 1858]", "events that it names",
     "he had half written a letter that gave all of the claim to Wallace", "no"),
    (2337, AW, JH, "Oct. 6. 1858", "6 October 1858", "none needed",
     "he thanks Hooker and Lyell for what they did with it", "no"),
    (2405, CD, AW, "Jan. 25th", "25 January [1859]", "the letters that it answers",
     "Darwin had no part in what Lyell and Hooker decided", "no"),
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(TABLE)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/letters-of-1858.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(data.splitlines()) - 1} rows in extract/letters-of-1858.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
