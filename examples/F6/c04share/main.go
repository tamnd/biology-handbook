package main

import "fmt"

// region function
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
			count++
		case 'A', 'T':
			// a good letter, but not one that we count
		default:
			return 0, fmt.Errorf("letter %q at place %d "+
				"is not A, C, G or T", s[i], i+1)
		}
	}
	return float64(count) / float64(len(s)), nil
}

// endregion
// region report
// report prints the share of G and C, or why there is none.
func report(s string) {
	share, err := gcFraction(s)
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	fmt.Printf("%.2f\n", share)
}

// endregion

func main() {
	report("GGGCGGCGACCT")
	report("GGGCGGNGACCT")
	report("")
}
