// The repaired ticks: the loop counts whole numbers.
package main

import "fmt"

func main() {
	// region repair
	for i := range 4 {
		fmt.Printf("tick at %.1f\n", float64(i)/10)
	}
	// endregion
}
