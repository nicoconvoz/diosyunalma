// Package tejido weaves the captain's series/parallel idea on top of the
// basement of Finding 165, the field with one element.
//
// An object is recorded by its point count N(q) over the field with q
// elements, a polynomial in q with nonnegative integer coefficients. Over F1
// one reads it at q = 1. Parallel is disjoint union (counts add), series is
// product (counts multiply), and the dimension is the degree in q.
package tejido

import "math"

// Objeto is a point-count polynomial: coef[k] is the coefficient of q^k.
type Objeto struct{ coef []float64 }

func nuevo(c []float64) Objeto {
	n := len(c)
	for n > 1 && c[n-1] == 0 {
		n--
	}
	return Objeto{coef: append([]float64(nil), c[:n]...)}
}

// Punto is Spec of a field: dimension 0, one point over every field.
func Punto() Objeto { return nuevo([]float64{1}) }

// Recta is the affine line: the thread, q points over F_q.
func Recta() Objeto { return nuevo([]float64{0, 1}) }

// Proyectivo is P^n: 1 + q + ... + q^n.
func Proyectivo(n int) Objeto {
	c := make([]float64, n+1)
	for i := range c {
		c[i] = 1
	}
	return nuevo(c)
}

// Paralelo is the disjoint union: counts add.
func Paralelo(a, b Objeto) Objeto {
	n := max(len(a.coef), len(b.coef))
	c := make([]float64, n)
	for i, v := range a.coef {
		c[i] += v
	}
	for i, v := range b.coef {
		c[i] += v
	}
	return nuevo(c)
}

// Serie is the product: counts multiply, dimensions add.
func Serie(a, b Objeto) Objeto {
	c := make([]float64, len(a.coef)+len(b.coef)-1)
	for i, x := range a.coef {
		for j, y := range b.coef {
			c[i+j] += x * y
		}
	}
	return nuevo(c)
}

// FactorialQ is [n]_q! = prod_{k=1..n} (1 + q + ... + q^{k-1}), the number of
// complete flags in F_q^n; at q = 1 it melts into n!, the permutations.
func FactorialQ(n int) Objeto {
	x := Punto()
	for k := 1; k <= n; k++ {
		x = Serie(x, Proyectivo(k-1))
	}
	return x
}

// Contar evaluates the count at q.
func (o Objeto) Contar(q float64) float64 {
	s := 0.0
	for k := len(o.coef) - 1; k >= 0; k-- {
		s = s*q + o.coef[k]
	}
	return math.Round(s*1e9) / 1e9
}

// Dimension is the degree in q.
func (o Objeto) Dimension() int { return len(o.coef) - 1 }
