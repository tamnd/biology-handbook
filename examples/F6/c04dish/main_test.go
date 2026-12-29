package main

// The second line is wrong on purpose: divide doubles its own
// copy, and the box in main keeps its 100.
func Example() {
	main()
	// Output:
	// in the function: 200
	// in main:         100
}
