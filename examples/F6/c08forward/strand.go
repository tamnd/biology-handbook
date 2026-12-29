package main

import "fmt"

// region reverse
// pairs gives the letter that pairs with each letter.
var pairs = map[byte]byte{'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}

// reverseComplement should turn the strand, and forgets it.
func reverseComplement(dna string) (string, error) {
	other := make([]byte, len(dna))
	for i := range len(dna) {
		partner, ok := pairs[dna[i]]
		if !ok {
			return "", fmt.Errorf("no partner for %q", dna[i])
		}
		other[i] = partner
	}
	return string(other), nil
}

// endregion
