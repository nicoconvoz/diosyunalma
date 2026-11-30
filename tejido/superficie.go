package tejido

import (
	"math"
	"sort"
)

// THE FABRIC THAT EXISTS: the surface E x E for the curve E: y^2 = x^3 + x + 1
// over F_p. Four threads live on it:
//
//	f1 = E x {o}   (horizontal fibre)
//	f2 = {o} x E   (vertical fibre)
//	D  = diagonal  {(x, x)}
//	G  = graph of Frobenius {(x, pi x)}
//
// Their crossings, counted by hand (genus 1, so self-crossings vanish):
//
//	f1.f1 = f2.f2 = D.D = G.G = 0
//	f1.f2 = 1, f1.D = f2.D = 1
//	f1.G  = p      (pi x = o has the single root o, with multiplicity deg pi = p)
//	f2.G  = 1
//	D.G   = N      (fixed points of pi = the points of E over F_p)
//
// Weil's argument: the fabric has exactly one positive direction (Hodge
// index). Restricted to D and G orthogonally to the fibres this reads
// m^2 + a m n + p n^2 >= 0 with a = p + 1 - N, which is Hasse's bound.

// PuntosCurva counts the points of y^2 = x^3 + x + 1 over F_p, infinity
// included, using Euler's criterion for each x.
func PuntosCurva(p int) int {
	n := 1
	for x := 0; x < p; x++ {
		r := (x*x%p*x + x + 1) % p
		switch {
		case r == 0:
			n++
		case potMod(r, (p-1)/2, p) == 1:
			n += 2
		}
	}
	return n
}

func potMod(b, e, m int) int {
	r, b := 1, b%m
	for e > 0 {
		if e&1 == 1 {
			r = r * b % m
		}
		b = b * b % m
		e >>= 1
	}
	return r
}

// PrimosBuenos lists the primes 5 <= p <= tope where the curve is smooth
// (its discriminant is -16*31, so 2 and 31 are bad; 3 is skipped to match
// the 427 islands of Finding 167).
func PrimosBuenos(tope int) []int {
	criba := make([]bool, tope+1)
	var ps []int
	for p := 2; p <= tope; p++ {
		if criba[p] {
			continue
		}
		for m := p * p; m <= tope; m += p {
			criba[m] = true
		}
		if p >= 5 && p != 31 {
			ps = append(ps, p)
		}
	}
	return ps
}

// Gram is the crossing matrix of (f1, f2, D, G) over F_p.
func Gram(p int) [4][4]float64 { return gramConConteo(p, PuntosCurva(p)) }

func gramConConteo(p, n int) [4][4]float64 {
	P, N := float64(p), float64(n)
	return [4][4]float64{
		{0, 1, 1, P},
		{1, 0, 1, 1},
		{1, 1, 0, N},
		{P, 1, N, 0},
	}
}

// Autovalores returns the sorted eigenvalues of a symmetric 4x4 matrix
// (cyclic Jacobi rotations).
func Autovalores(m [4][4]float64) []float64 {
	a := m
	for barrido := 0; barrido < 100; barrido++ {
		off := 0.0
		for i := 0; i < 4; i++ {
			for j := i + 1; j < 4; j++ {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < 4; p++ {
			for q := p + 1; q < 4; q++ {
				if a[p][q] == 0 {
					continue
				}
				th := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := math.Copysign(1, th) / (math.Abs(th) + math.Sqrt(th*th+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < 4; k++ {
					akp, akq := a[k][p], a[k][q]
					a[k][p] = c*akp - s*akq
					a[k][q] = s*akp + c*akq
				}
				for k := 0; k < 4; k++ {
					apk, aqk := a[p][k], a[q][k]
					a[p][k] = c*apk - s*aqk
					a[q][k] = s*apk + c*aqk
				}
			}
		}
	}
	ev := []float64{a[0][0], a[1][1], a[2][2], a[3][3]}
	sort.Float64s(ev)
	return ev
}
