// A record and its clean copy, with a wrong result.
package main

import "fmt"

func main() {
	// region shared
	raw := []float64{3750, 3800, 32500, 3450}
	clean := raw
	clean[2] = 3250
	fmt.Println("raw:  ", raw)
	fmt.Println("clean:", clean)
	// endregion
}
