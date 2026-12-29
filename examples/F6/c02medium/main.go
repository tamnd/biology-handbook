// This program gives a wrong number: 20 is for 1 L, and 250 counts mL.
package main

import "fmt"

// region program
func main() {
	sugar := 20.0
	volume := 250.0
	fmt.Printf("weigh %.1f g of sugar\n", sugar*volume)
}

// endregion
