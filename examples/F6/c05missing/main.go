// Three names, one count that is not zero.
package main

import "fmt"

func main() {
	// region missing
	counts := map[string]int{"tree sparrow": 4, "cattle egret": 0}
	n, ok := counts["cattle egret"]
	fmt.Println("cattle egret", n, ok)
	n, ok = counts["great egret"]
	fmt.Println("great egret ", n, ok)
	// endregion
}
