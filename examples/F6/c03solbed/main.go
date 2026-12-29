// Beans along a bed of 200 cm, one bean at each 25 cm.
package main

import "fmt"

func main() {
	// region loop
	beans := 0
	for place := 0; place <= 200; place += 25 {
		beans++
	}
	fmt.Println(beans, "beans")
	// endregion
}
