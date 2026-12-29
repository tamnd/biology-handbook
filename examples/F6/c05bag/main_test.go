package main

import "testing"

func TestTakeOff(t *testing.T) {
	bird := penguin{species: "Gentoo", flipper: 211, mass: 4750}
	takeOffCopy(bird, 250)
	if bird.mass != 4750 {
		t.Errorf("the copy changed the bird: %g g", bird.mass)
	}
	takeOff(&bird, 250)
	if bird.mass != 4500 {
		t.Errorf("got %g g, want 4500 g", bird.mass)
	}
}
