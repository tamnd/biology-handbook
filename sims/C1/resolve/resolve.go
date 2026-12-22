package main

import "math"

// The physics of the resolve simulation. Two points of light sit a chosen
// distance apart. Each one is spread by the lens into its diffraction disc, the
// Airy pattern. The eye sees the sum of the two discs, because the two points do
// not share a phase. The question is whether the sum still shows two peaks or
// has merged into one blob.
//
// All distances are in the plane of the object, in nanometres. The wavelength
// lambda is in nanometres and the numerical aperture na has no unit.

// airy gives the intensity of one Airy disc at the radius r, as a fraction of
// its value at the centre. It is the standard pattern [2 J1(v)/v]^2, with
// v = 2 pi na r / lambda. The first dark ring sits at v = 3.8317, which is the
// radius r = 0.61 lambda / na.
func airy(r, lambda, na float64) float64 {
	v := 2 * math.Pi * na * math.Abs(r) / lambda
	if v < 1e-9 {
		return 1
	}
	t := 2 * besselJ1(v) / v
	return t * t
}

// besselJ1 is the Bessel function of the first kind of order one. The standard
// library has it, so this is only a named wrapper for the rest of the file.
func besselJ1(x float64) float64 { return math.J1(x) }

// intensity gives the brightness the eye sees at the point x, for two equal
// sources a distance sep apart, centred on zero. The two discs are added, not
// their amplitudes, because the light of the two points does not share a phase.
func intensity(x, sep, lambda, na float64) float64 {
	return airy(x-sep/2, lambda, na) + airy(x+sep/2, lambda, na)
}

// centreCurvature gives the second derivative of the summed intensity at the
// midpoint between the two sources. By symmetry the first derivative there is
// zero. When the curvature is positive the midpoint is a dip, so the eye sees
// two peaks and the points are resolved. When it is negative the midpoint is
// the top of one blob, so the points have merged. The crossing from one to the
// other, where the curvature is zero, is the Sparrow limit.
func centreCurvature(sep, lambda, na float64) float64 {
	h := lambda / na * 1e-4
	return (intensity(h, sep, lambda, na) - 2*intensity(0, sep, lambda, na) + intensity(-h, sep, lambda, na)) / (h * h)
}

// resolved reports whether two sources a distance sep apart show as two peaks.
// The magnification mag is cosmetic. It scales every distance in the image by
// the same factor, which means the separation and the width of each disc grow
// together, so the shape of the summed blob and the sign of the curvature at
// its midpoint do not change. The model shows this by scaling the separation
// and the wavelength by mag together, which leaves v = 2 pi na r / lambda and
// so the whole pattern unchanged. It is a parameter only so a test can show
// that no magnification turns one blob into two.
func resolved(sep, lambda, na, mag float64) bool {
	return centreCurvature(sep*mag, lambda*mag, na) > 0
}

// abbe gives the Abbe resolution d = lambda / (2 na), the smallest distance a
// microscope of this wavelength and aperture is said to resolve.
func abbe(lambda, na float64) float64 { return lambda / (2 * na) }

// sparrow finds the separation at which the two peaks just merge, that is the
// separation where the curvature at the midpoint is zero. It uses a bisection
// between a separation small enough to be merged and one wide enough to be
// resolved. The answer lies near the Abbe distance.
func sparrow(lambda, na float64) float64 {
	lo, hi := 0.01*abbe(lambda, na), 3*abbe(lambda, na)
	// centreCurvature is negative at lo (merged) and positive at hi (resolved).
	for range 100 {
		mid := (lo + hi) / 2
		if centreCurvature(mid, lambda, na) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}
