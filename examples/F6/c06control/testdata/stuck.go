// The share of G and C in a short piece of DNA. The function comes
// from Chapter 4.
package main

import "fmt"

// gcFraction gives the share of G and C among the letters of s,
// a number from 0 to 1. It gives an error when s is empty or
// holds a letter other than A, C, G and T.
func gcFraction(s string) (float64, error) {
	if len(s) == 0 {
		return 0, fmt.Errorf("the sequence is empty")
	}
	count := 0
	for i := range len(s) {
		switch s[i] {
		case 'G', 'C':
			count = 1 // the fault: it should be count++
		case 'A', 'T':
			// a good letter, but not one that we count
		default:
			return 0, fmt.Errorf("letter %q at place %d "+
				"is not A, C, G or T", s[i], i+1)
		}
	}
	return float64(count) / float64(len(s)), nil
}

func main() {
	share, err := gcFraction("TCGA")
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	fmt.Println(share)
}
