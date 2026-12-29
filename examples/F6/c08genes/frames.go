package main

// openFrame is a piece of a strand from ATG to a stop.
type openFrame struct {
	start  int // index of the letter A of ATG in the strand
	codons int // number of codons before the stop
}

// region search
// openFrames finds the open frames of one strand in one frame
// (shift 0, 1 or 2) with at least the given number of codons.
func openFrames(strand string, shift, least int) []openFrame {
	var found []openFrame
	start := -1 // -1 means that no frame is open
	for i := shift; i+3 <= len(strand); i += 3 {
		switch strand[i : i+3] {
		case "ATG":
			if start < 0 {
				start = i
			}
		case "TAA", "TAG", "TGA":
			codons := (i - start) / 3
			if start >= 0 && codons >= least {
				found = append(found, openFrame{start, codons})
			}
			start = -1
		}
	}
	return found
}

// endregion
