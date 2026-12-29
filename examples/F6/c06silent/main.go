// A share of G and C that is wrong for small letters, on purpose.
package main

import "fmt"

// region share
// gcShare gives the share of G and C among the letters of s.
func gcShare(s string) float64 {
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
	// region use
	fmt.Println(gcShare("ACGCGTGGCATA"))
	fmt.Println(gcShare("ACGCGTggcata"))
	// endregion
}
