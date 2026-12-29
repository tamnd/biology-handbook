// region program
// One bean, one question: is it heavy enough to sow?
package main

import "fmt"

func main() {
	massMilligrams := 420
	limitMilligrams := 350

	if massMilligrams > limitMilligrams {
		fmt.Println("sow it")
	} else {
		fmt.Println("keep it for the kitchen")
	}
}

// endregion
