// Ticks prints the ticks of an axis from 0 to 0.3, and one of
// them is missing.
package main

import "fmt"

func main() {
	// region fault
	step := 0.1
	for v := 0.0; v <= 0.3; v += step {
		fmt.Printf("tick at %.1f\n", v)
	}
	// endregion
}
