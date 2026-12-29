package main

func Example() {
	main()
	// Output:
	// i = 0   letter 'A'   gc = 0
	// i = 1   letter 'T'   gc = 0
	// i = 2   letter 'G'   gc = 1
	// i = 3   letter 'C'   gc = 2
	// i = 4   letter 'G'   gc = 3
	// i = 5   letter 'A'   gc = 3
	// 3 of 6 letters are G or C
}
