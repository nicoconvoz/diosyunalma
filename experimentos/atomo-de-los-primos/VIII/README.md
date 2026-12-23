# VIII · Telar e Hiperespacio

**Jesús Nicolás Astorga (Nico)** concibió el Átomo de los Primos y el murciélago y propuso unir el Telar con Hiperespacio. **Yui (ChatGPT, OpenAI)** asistió en la derivación, la implementación y la auditoría numérica. El trabajo retoma el Telar desarrollado por Nico con el Doc.

[Serie completa](../README.md) · [Contrato R6](../../../docs/atomo/TELAR-R6-CONTRATO.md) · [Acta de fase II](../../../docs/atomo/TELAR-FASE2-ACTA.md) · [Murciélago original](https://github.com/nicoconvoz/Hiperespacio/blob/v1.8.1/tejido/murcielago.go)

## ¿Cuándo se oye el borde?

Con 17 sitios ajustados a los primeros 32 ecos normalizados, la primera discrepancia aparece en el paso **33**. Su magnitud es aproximadamente $1{,}795\times10^{-117}$. Una corrida exploratoria con umbral $10^{-100}$ recién la detectaba en el paso 50. El verificador usa intervalos y comprueba que el error en el paso 33 excluye el cero.

| Sitios | Ecos de ajuste | Primera discrepancia | Cota superior del error máximo hasta 512 |
|---:|---:|---:|---:|
| 5 | 8 | 9 | 0,639 |
| 9 | 16 | 17 | 0,000130 |
| 13 | 24 | 25 | $3{,}36\times10^{-16}$ |
| 17 | 32 | 33 | $8{,}21\times10^{-32}$ |

Las cotas se redondean hacia arriba. El error es absoluto en unidades de $c_0$. En la cadena de cinco sitios, medir sólo el paso 512 daría 0,02656 y ocultaría el error máximo de 0,63884.

## Cómo repetirlo

Desde esta carpeta, con Python 3 en un entorno virtual y las aserciones habilitadas, ejecutar

~~~sh
python -m pip install python-flint==0.9.0
python telar_verificado.py
~~~

[Verificador](telar_verificado.py) · [Salida de referencia](resultados.txt)

Arb usa 4096 bits. Cada fila muestra el número de sitios, la magnitud de la discrepancia en el paso $2d+1$, la cota del máximo y el error del último paso. Una aserción fallida exige revisar el cálculo o su precisión.

## Construcción y control

Definimos $\xi(s)=\Gamma(1+s/2)\pi^{-s/2}(s-1)\zeta(s)$. Con $s=1/(1-w)$ tomamos

$$
\frac{\xi'(s)}{\xi(s)}=\frac{c_0}{2}+\sum_{n\ge1}c_n w^n,\qquad r_n=c_n/c_0.
$$

La derivada se toma respecto de $s$ antes de sustituir. La serie regularizada en 1 aporta los coeficientes sin consultar una tabla de alturas. Definimos el funcional $M(T_n)=r_n$ sobre los polinomios de Chebyshev. Como $T_n(\cos\theta)=\cos(n\theta)$, los momentos ordinarios se obtienen por expansión binomial.

La recurrencia de polinomios ortogonales normalizados en 1 da una matriz tridiagonal $P$. En el último sitio se conserva la probabilidad de volver y se asigna el resto a quedarse. El verificador controla la positividad de las normas y de las transiciones permitidas. Cada fila suma uno por construcción. La lectura es

$$
\widehat r_n=(T_n(P))_{00}.
$$

Es una combinación con signo de retornos. La probabilidad ordinaria de retorno sería $(P^n)_{00}$. Se adapta la idea de comparar retornos de Hiperespacio con una dinámica distinta.

Para una distancia $d$ al extremo, un recorrido que vuelve al origen necesita $2d$ pasos para tocarlo y regresar. Usar el bucle modificado exige un paso más. Por ello el cierre conserva los momentos hasta grado $2d$, también en la base de Chebyshev. El primer cambio posible es $2d+1$. Que efectivamente cambie se comprueba por intervalos en los cuatro tamaños. Contener cero en los errores anteriores expresa compatibilidad numérica. La igualdad proviene de la recurrencia y la localidad.

## Alcance y relación con Riemann

Para construir cada cadena se usan $r_0,\ldots,r_{2d}$ y para evaluarla se prolonga la misma serie hasta 512. Esta comparación interna es retrospectiva. No hubo un ensayo ciego independiente. El cálculo usa la función completada y la zeta regularizada de Arb. Quedan fuera de esta auditoría los algoritmos internos de la biblioteca y la certificación completa del contrato R6.

Como deducción separada, bajo la hipótesis de Riemann, $w_\rho=1-1/\rho$ tiene módulo uno para cada cero no trivial. En la representación de Li, la segunda diferencia de $1-w_\rho^n$ es $w_\rho^n(2-w_\rho-w_\rho^{-1})=w_\rho^n/|\rho|^2$. Al agrupar conjugados y contar multiplicidades resulta

$$
r_n=\frac{\sum_\rho |\rho|^{-2}\cos(n\arg w_\rho)}{\sum_\rho |\rho|^{-2}},
\qquad |r_n|\le1.
$$

Esta deducción usa RH como premisa. El verificador finito prescinde de ella. El ensayo no demuestra RH, no verifica una prueba en Lean y no establece que un operador infinito construido sólo con primos recupere todo el espectro. «Átomo» designa aquí un modelo matemático.

[Antecedentes de Keiper y Li en la exposición de Arias de Reyna](https://personal.us.es/arias/56-2RHB.pdf) · [El signo en el Telar](../../../docs/atomo/TELAR-EL-SIGNO.md)
