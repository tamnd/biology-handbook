# The parties of the Biological Weapons Convention

Who joined the Biological Weapons Convention, and when, from the list that the United Nations published in October 2026.

- `extract/parties.csv`: 189 states, the first day on which each signed (`first_signature`, empty when it did not sign), the first day on which it handed in its papers (`first_deposit`), and the kind of that paper (ratification, accession or succession).
- `extract/by-year.csv`: for each year from 1972 to 2026, the number of states that joined (`joined`) and the number of parties at the end of the year (`parties`). The year 2026 ends on 9 October.
- `extract/outside.csv`: the eight states that are not parties, and whether they have signed.
- `extract/returns.csv`: for each year from 1987 to 2025, how many states sent a return of the confidence-building measures.

Limits. A state may hand in its papers in London, Moscow and Washington, on different days: we took the first. Before 26 March 1975 a deposit did not make a state bound, since the Convention was not yet in force. States that no longer exist, such as Czechoslovakia, are not in the list of 2026, so the early numbers of parties in `by-year.csv` count only the states of today. The returns of some early years differ by one or two between documents of the United Nations: we took the figure of 2026.
