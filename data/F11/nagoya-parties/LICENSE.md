# Licence of the data

- The list of the Parties to the Nagoya Protocol and the records of the certificates are from the Secretariat of the Convention on Biological Diversity. Its page on copyright, https://www.cbd.int/copyright, says that "All official texts, data and documents are in the public domain" and that they "may be freely downloaded, copied and printed provided no change to the content is introduced, and the source is acknowledged".
- The borders in `world.csv` and the points in `small-countries.csv` are from Natural Earth, 1:110 million, which is in the public domain, https://www.naturalearthdata.com/about/terms-of-use/.
- The extracts hold counts and a choice of fields. We changed no field that we copied. The column `status` of `parties.csv` is our own: `fetch.py` says how it follows from the date.

The public records of the certificates also hold the names and addresses of officers. The extracts do not hold them, and `fetch.py` does not ask for them.

`fetch.py` is under the code licence of this repository (LICENSE-CODE).

licence_checked_on: 2026-12-29
