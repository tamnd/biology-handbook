# How to cite the data

Biology 3.0, data set `F7/yeast-two-reads`: raw reads of baker's yeast from two machines, and their errors counted against the known genome, made on 2026-12-29. Cite the sources below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| enaf7ch11 | the first 228,578 short reads of run SRR37344480 and the first 353 long reads of run SRR37344447 | 510 reads in short.fastq, 12 in long.fastq |
| ensemblf7ch11 | the genome R64-1-1, 12,157,105 letters | 10 stretches in known.fasta |

The rule that tells a gap in a run from another gap is that of wenger2019. The files placed.csv, errors.csv, totals.csv, rounds.csv, runs.csv, fields.csv and depth.csv were computed by this repository.
