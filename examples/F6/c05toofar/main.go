// The same list, and a program that reads one box too far.
package main

import "fmt"

func main() {
	birds := []string{"sparrow", "dove", "sparrow"}
	birds = append(birds, "egret")
	last := len(birds)
	fmt.Println("the last was a", birds[last])
}
