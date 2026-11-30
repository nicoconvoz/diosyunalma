package tejido

import (
	"math"
	"testing"
)

// The curve y^2 = x^3 + x + 1 over F_5 has 9 points (8 affine + infinity),
// counted by hand: x=0,2,3,4 give two points each, x=1 gives none.
// So a_5 = 5 + 1 - 9 = -3, matching Finding 167.
func TestCurveCountOverF5ByHand(t *testing.T) {
	if n := PuntosCurva(5); n != 9 {
		t.Errorf("PuntosCurva(5) = %d, want 9", n)
	}
}

// The fabric E x E over F_p: the Gram matrix of fibre E x o, fibre o x E,
// diagonal and Frobenius graph. Entries derived by hand in superficie.go.
func TestGramMatrixOverF5(t *testing.T) {
	g := Gram(5)
	want := [4][4]float64{
		{0, 1, 1, 5},
		{1, 0, 1, 1},
		{1, 1, 0, 9},
		{5, 1, 9, 0},
	}
	if g != want {
		t.Errorf("Gram(5) = %v, want %v", g, want)
	}
}

// Jacobi must reproduce a known spectrum.
func TestEigenvaluesKnownMatrix(t *testing.T) {
	m := [4][4]float64{{2, 1, 0, 0}, {1, 2, 0, 0}, {0, 0, -1, 0}, {0, 0, 0, 5}}
	ev := Autovalores(m)
	want := []float64{-1, 1, 3, 5}
	for i := range want {
		if math.Abs(ev[i]-want[i]) > 1e-12 {
			t.Fatalf("Autovalores = %v, want %v", ev, want)
		}
	}
}

// HODGE INDEX, pre-registered: on every good island the fabric has EXACTLY
// one positive direction. This is the tension of the cloth.
func TestHodgeIndexOnEveryGoodIsland(t *testing.T) {
	for _, p := range PrimosBuenos(3000) {
		pos := 0
		for _, e := range Autovalores(Gram(p)) {
			if e > 1e-9 {
				pos++
			}
		}
		if pos != 1 {
			t.Fatalf("p=%d: %d positive directions, want 1", p, pos)
		}
	}
}

// From the index the bowl follows: m^2 + a m n + p n^2 >= 0, i.e. a^2 < 4p
// (Hasse). The fabric counts, and counting is never negative.
func TestHasseFollowsFromTheFabric(t *testing.T) {
	for _, p := range PrimosBuenos(3000) {
		a := p + 1 - PuntosCurva(p)
		if a*a >= 4*p {
			t.Fatalf("p=%d: a=%d breaks Hasse", p, a)
		}
	}
}

// Control: a fake count that breaks Hasse must break the index too - the
// fabric gains a second positive direction. The detector is not blind.
func TestFakeCountBreaksTheFabric(t *testing.T) {
	p := 101
	g := gramConConteo(p, p+1+21) // a = -21, a^2 = 441 > 404
	pos := 0
	for _, e := range Autovalores(g) {
		if e > 1e-9 {
			pos++
		}
	}
	if pos < 2 {
		t.Errorf("fake count kept %d positive directions, want >= 2", pos)
	}
}
