// region program
// A morning list of birds, in the order in which they came.
package main

import "fmt"

func main() {
	birds := []string{"sparrow", "dove", "sparrow"}
	birds = append(birds, "egret")
	fmt.Println(len(birds), "birds, the first was a", birds[0])
	for i, name := range birds {
		fmt.Println(i, name)
	}
}

// endregion
