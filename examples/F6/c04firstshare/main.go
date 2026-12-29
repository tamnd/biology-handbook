package main

import "fmt"

// region program
// gcFraction gives the share of G and C among the letters of s.
func gcFraction(s string) float64 {
	count := 0
	for i := range len(s) {
		if s[i] == 'G' || s[i] == 'C' {
			count++
		}
	}
	return float64(count) / float64(len(s))
}

// endregion

func main() {
	fmt.Printf("%.2f\n", gcFraction("GGGCGGCGACCT"))
	fmt.Printf("%.2f\n", gcFraction("gggcggcgacct"))
	fmt.Printf("%.2f\n", gcFraction(""))
}
