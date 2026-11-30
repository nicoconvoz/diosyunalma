package tejido

import "testing"

// A point of dimension 0 counts 1 over every field, and also over F1 (q -> 1).
func TestPointCountsOneEverywhere(t *testing.T) {
	for _, q := range []float64{2, 3, 7, 1} {
		if got := Punto().Contar(q); got != 1 {
			t.Errorf("Punto().Contar(%v) = %v, want 1", q, got)
		}
	}
	if d := Punto().Dimension(); d != 0 {
		t.Errorf("Punto().Dimension() = %d, want 0", d)
	}
}

// Parallel is disjoint union: counts ADD at every q.
func TestParallelAddsCounts(t *testing.T) {
	a, b := Proyectivo(2), Recta()
	for _, q := range []float64{2, 5, 1} {
		want := a.Contar(q) + b.Contar(q)
		if got := Paralelo(a, b).Contar(q); got != want {
			t.Errorf("Paralelo count at q=%v = %v, want %v", q, got, want)
		}
	}
}

// Series is product: counts MULTIPLY at every q, and dimensions add.
func TestSeriesMultipliesCountsAndAddsDimension(t *testing.T) {
	a, b := Proyectivo(2), Proyectivo(3)
	for _, q := range []float64{2, 5, 1} {
		want := a.Contar(q) * b.Contar(q)
		if got := Serie(a, b).Contar(q); got != want {
			t.Errorf("Serie count at q=%v = %v, want %v", q, got, want)
		}
	}
	if d := Serie(a, b).Dimension(); d != 5 {
		t.Errorf("Serie dimension = %d, want 5", d)
	}
}

// P1 x P1 over F_p has (p+1)^2 points: checked against a brute-force count of
// pairs of points of the projective line over F_5.
func TestSeriesMatchesBruteForceOverF5(t *testing.T) {
	line := 0
	for x := 0; x <= 5; x++ { // 5 affine points plus the point at infinity
		line++
	}
	want := float64(line * line)
	if got := Serie(Proyectivo(1), Proyectivo(1)).Contar(5); got != want {
		t.Errorf("P1xP1 over F5 = %v, want %v", got, want)
	}
}

// The thaw: P^n over F1 has n+1 points, and [n]_q! melts into n!.
func TestThawToF1(t *testing.T) {
	if got := Proyectivo(4).Contar(1); got != 5 {
		t.Errorf("P4 over F1 = %v, want 5", got)
	}
	if got := FactorialQ(5).Contar(1); got != 120 {
		t.Errorf("[5]_q! at q=1 = %v, want 120", got)
	}
	if got := FactorialQ(5).Contar(4); got != 3043425 {
		t.Errorf("[5]_q! at q=4 = %v, want 3043425 (Finding 165)", got)
	}
}

// THE CAPTAIN'S QUESTION, pre-registered: can dimension-0 points woven in
// series and parallel ever produce dimension? Verdict fixed before running:
// NO. Any weave of points stays dimension 0 - parallel gives more points,
// series of points is still one point. Dimension needs a THREAD (the line,
// whose count is q), not more points.
func TestPointsAloneNeverWeaveDimension(t *testing.T) {
	x := Punto()
	for i := 0; i < 20; i++ {
		x = Serie(Paralelo(x, Punto()), Paralelo(Punto(), Punto()))
	}
	if d := x.Dimension(); d != 0 {
		t.Errorf("weave of points has dimension %d, want 0", d)
	}
	if d := Serie(x, Recta()).Dimension(); d != 1 {
		t.Errorf("adding one thread gives dimension %d, want 1", d)
	}
}
