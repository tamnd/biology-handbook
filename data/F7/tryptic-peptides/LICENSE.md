# Licence of the data

The three spectra come from the project PXD037983 of the PRIDE archive [@pridepxd037983], which its authors made public under CC0 1.0 (the licence is named on the page of the project, https://www.ebi.ac.uk/pride/archive/projects/PXD037983). The sequence is entry P00698 of UniProt [@uniprotlysozymehen], and the rivals are pieces of the yeast proteome UP000002311 of UniProt [@uniprotyeastproteome], both under CC BY 4.0 (https://www.uniprot.org/help/license).

- The peak list OE0087.mgf was downloaded from https://ftp.pride.ebi.ac.uk/pride/data/archive/2023/01/PXD037983/ and P00698.fasta and the yeast proteome (release 2026_04, 6,067 proteins) from https://rest.uniprot.org/uniprotkb/ on 2026-12-29. They are not kept here.
- We took three of its 12,053 spectra, wrote the heights as a percentage of the tallest peak, and cut the first 18 amino acids off the sequence.
- Use the extract freely for teaching and research, and cite the project, its paper and UniProt as `CITATION.md` says.

The files of `extract/` are under the licence of the book (LICENSE). `fetch.py` is under the code licence of this repository (LICENSE-CODE).

licence_checked_on: 2026-12-29
