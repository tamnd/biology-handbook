// A record and its clean copy, repaired.
package main

import "fmt"

func main() {
	raw := []float64{3750, 3800, 32500, 3450}
	// region copied
	clean := make([]float64, len(raw))
	copy(clean, raw)
	clean[2] = 3250
	// endregion
	fmt.Println("raw:  ", raw)
	fmt.Println("clean:", clean)
}
