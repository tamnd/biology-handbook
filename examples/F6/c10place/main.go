// Where on the paper does the flipper of a penguin stand?
package main

import "fmt"

// region place

// place turns a value into a place on the paper. The value lo
// goes to the place from, and the value hi goes to the place to.
func place(v, lo, hi, from, to float64) float64 {
	share := (v - lo) / (hi - lo)
	return from + share*(to-from)
}

func main() {
	for _, mm := range []float64{170, 181, 200, 235} {
		x := place(mm, 170, 235, 60, 385)
		fmt.Printf("flipper %.0f mm: x = %.0f\n", mm, x)
	}
}

// endregion
