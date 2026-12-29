// A function of a stranger, with a name that says nothing.
package main

import "fmt"

// region stranger
func f(xs []float64) int {
	for i := 1; i < len(xs); i++ {
		if xs[i] < xs[i-1] {
			return i
		}
	}
	return -1
}

// endregion

func main() {
	fmt.Println(f([]float64{2, 5, 9, 8}))
	fmt.Println(f([]float64{3, 3, 4}))
	fmt.Println(f([]float64{}))
}
