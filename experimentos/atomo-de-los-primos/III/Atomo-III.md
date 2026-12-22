# Átomo III · La Curva Madre y las 208 ramas

**Para Nico Astorga y el Doc · Laboratorio Diosyunalma**  
Idea del átomo y del Tambor de Nico. Derivación y pruebas numéricas de Yui (ChatGPT). Propuesta para revisión, sin reivindicar novedad. No se modificó el repositorio.

## Qué se ganó

En las partes I y II se diseñaba una cadena desde una lista de niveles reconstruidos. Aquí hay dos resultados diferentes. Primero, una cota para el error de la cola del teorema 7. Segundo, una red matemática de retardos y ganancias independientes de la lista de niveles. En la segunda aparecen cancelaciones de la señal. Las cancelaciones son ceros de transmisión, no modos propios. El experimento no constituye un átomo material ni una prueba de la hipótesis de Riemann.

## Lectura del taller

Revisé el [libro de enunciados](https://github.com/nicoconvoz/diosyunalma/blob/main/docs/teoremas/TEOREMAS.md) y estudié en detalle el [teorema 7, especialmente §1c](https://github.com/nicoconvoz/diosyunalma/blob/main/docs/teoremas/TEOREMA-CURVA-MADRE.md). No audité todas las pruebas.

* Astorga, DYN, Diosyunalma y el Río describen detección y ruptura en los coeficientes de Li bajo hipótesis. No identifico el índice n de Li con el tiempo físico del circuito.
* Trinidad y Cielo separan contribuciones dominantes. El Cielo exige líder estricto si hay varios cuartetos. En el circuito, dos modos igualmente amortiguados pueden persistir juntos. La separación por capas es una analogía para otra prueba.
* El Punto Medio y el Siete estudian relaciones aritméticas. La separación en pares e impares que aparece abajo usa la identidad clásica de eta. No se deduce del teorema de los primos gemelos ni del Siete.
* La Curva Madre da una cola geométrica local. Permite preguntar cuánto se aleja el extremo calculado del verdadero sin conocer el centro.

## 1. Una cota para el puente

Conservo la notación del taller. Sean n entero positivo, 0 < σ < 1, s = σ + it, θ = t/n en (0,2π), P = n^(−s). Sea T = ζ(s) − Σ_{j=1}^n j^(−s). La cola del modelo es Tᴹ = P/(exp(iθ)−1). El documento define

    D₁ = P n [1/(s−1) − 1/(it)],     D₂ = P σ/(12n).

**Precaución.** La suma absoluta infinita propuesta en §1c, leída con (s)_k como factorial ascendente, diverge para n y s fijos en este dominio. En efecto, |(s)_j| = |Γ(s+j)/Γ(s)| crece factorialmente, mientras que |(it)^j| sólo crece geométricamente. Además |B₂ₖ|/(2k)! = 2ζ(2k)/(2π)^(2k). Los sumandos absolutos ni siquiera tienden a cero. Euler–Maclaurin con corte finito y resto sigue siendo válida. La vía siguiente acota la diferencia de funciones directamente.

### Proposición para auditar

Definir

    J(θ) = 1/θ − cot(θ/2)/2,
    A = σ J′(θ) + (θ/2) J″(θ),
    I_k = k! ζ(k+1)/(2π−θ)^(k+1),
    B = (σ²+σ) I₂ + (σ+2/3) θ I₃ + (θ²/4) I₄.

Entonces

    |T − Tᴹ − D₁ − P A/n| ≤ n^(−σ−2) B.

Por tanto, el resto tal como se lo preguntaba el taller satisface

    |T − Tᴹ − D₁ − D₂| ≤ n^(−σ−1)|A − σ/12| + n^(−σ−2) B.

Es uniforme para 0 < θ ≤ 2π−δ con δ > 0 fijo. J se prolonga suavemente a cero, con J′(0) = 1/12. La cota se degrada al acercarse a 2π. No es una cota relativa cuando el error original se anula.

### Demostración

Usar la [fórmula de Hermite, DLMF 25.11.29](https://dlmf.nist.gov/25.11.E29) para ζ(s,n) y restar n^(−s). Con h = 1/n y logaritmo principal, definir para u ≥ 0

    F(u,y) = (1+iuy)^(−σ−iθ/u),    F(0,y) = exp(θy).
    G(u) = i ∫₀^∞ [F(u,y)−F(u,−y)]/(exp(2πy)−1) dy.

Aquí θ se mantiene fijo al variar u. Se obtiene exactamente

    T/P = n/(s−1) − 1/2 + G(h).

Expandiendo el denominador en exponenciales e integrando, la [fracción parcial de la cotangente, DLMF 4.22.3](https://dlmf.nist.gov/4.22.E3) da

    2∫₀^∞ sinh(θy)/(exp(2πy)−1) dy = J(θ).

Así G(0) = iJ, y P[n/(s−1) − 1/2 + G(0)] = Tᴹ + D₁. Para derivar sin la singularidad aparente en u, escribir F = exp(H) con

    H = −σ log(1+iuy) + θ y ∫₀¹ (1+iuyv)^(−1) dv.

Para y > 0 y cualquiera de los signos de y, |F| ≤ exp(θy), |∂ᵤH| ≤ σy + θy²/2 y |∂ᵤ²H| ≤ σy² + 2θy³/3. En u = 0 se tiene ∂ᵤH(0,y) = −i(σy + θy²/2). Al restar ambos signos,

    G′(0) = ∫₀^∞ [2σ y cosh(θy)+θ y² sinh(θy)]/(exp(2πy)−1) dy = A.

Para la segunda derivada, F″ = F[(H′)² + H″]. El factor 1/2 del resto de Taylor compensa los dos signos de y. Cada integral restante se acota mediante

    ∫₀^∞ y^k exp(θy)/(exp(2πy)−1) dy
       = k! Σ_{m≥1} (2πm−θ)^(−k−1) ≤ I_k,

pues 2πm−θ ≥ m(2π−θ). Estos mayorantes justifican las derivadas bajo la integral por convergencia dominada. Se concluye |G(h)−G(0)−hA| ≤ h² B. Multiplicar por |P| da la afirmación.

### Pruebas de la cota

En puente.py, 50 cifras decimales para la evaluación de T con ζ(s,n+1). Grilla de 6 cortes, 5 valores de σ y 10 de θ. En 300 casos el peor cociente error/cota fue 0,527451. La corrección mejoró el error en 192 y lo empeoró en 108. Un límite matemático no obliga a que la nueva aproximación sea siempre más precisa.

| t = 1000, σ = ½ | Error con D₁+D₂ | Error con D₁+P A/n | Mejora |
|---|---:|---:|---:|
| θ = 0,5 | 1,78e−8 | 2,37e−11 | 750× |
| θ = 1 | 2,11e−7 | 3,20e−10 | 662× |
| θ = 2 | 2,97e−6 | 7,16e−9 | 414× |
| θ = 4 | 1,06e−4 | 1,37e−6 | 77× |

Al sumar la cola corregida a la espiral y minimizar el módulo cuadrado, 128 términos dieron 79 valles bajo el umbral entre 10 y 200. Error máximo observado en altura de 6,75e−8 como cota redondeada. La cota analítica anterior es de amplitud, no de posición. La corrección depende de la frecuencia, por eso ensayé también una red fija.

## 2. El Tambor con retardos fijos

Experimento independiente del lema. Se conserva la fase del Tambor y se usa el [desarrollo alternante de eta, DLMF 25.2.3](https://dlmf.nist.gov/25.2.E3). Para s = 1/2 + it,

    η(s) = (1−2^(1−s)) ζ(s).

El factor nunca se anula en esta recta porque |2^(1−s)| = √2. Este procedimiento codifica una identidad conocida de zeta. La lista de alturas no entra en la construcción.

Cada rama j retrasa la señal en log(j) unidades y la multiplica por (−1)^(j−1)/√j. Se combinan las sumas parciales desde N hasta N+M con pesos binomiales C(M,k)/2^M. Esto equivale a M promedios sucesivos entre vecinos. Las primeras N ramas quedan intactas y las últimas M reciben pesos decrecientes fijos. El CSV ramas.csv contiene el diseño con N = 160, M = 48. Si una unidad de retardo se fija en τ₀ segundos, t = 2π f τ₀. La escala de las partes I y II era otra.

### Cota verificable del filtro

Sea f(x) = x^(−s). El resto de cada suma alterna comienza en N+k+1. Al promediar los M+1 restos y agrupar por distancia al corte, queda, salvo signo global, una serie alternada de diferencias M-ésimas de f, dividida por 2^M. Es una combinación finita de series convergentes. Integrando la derivada M-ésima en el cubo unidad, |Δ^M f(x)| ≤ |(s)_M| x^(−σ−M). Para M ≥ 1, σ = 1/2 y b = N+1, sumar en valor absoluto y acotar por primer término más integral da

    |η − filtro| ≤ b^(−1/2) [1 + b/(M−1/2)] ∏_{j=0}^{M−1} √[(j+1/2)²+t²]/(2b).

Para |t| ≤ 200 el lado derecho es menor que 6,43e−11 en aritmética exacta. No incluye errores de componentes ni redondeo.

### Lectura y controles

Barrido de 10 a 200 con paso 0,05. Refinamiento de mínimos por Brent. Se acepta potencia menor que 10⁻⁸. Los objetivos se calcularon con mpmath después de la búsqueda de puente.py. Las siguientes pruebas reutilizaron esa tabla sólo para comparar al final. Ensayos exploratorios, sin prerregistro independiente.

| Red | Mínimos locales | Bajo el umbral |
|---|---:|---:|
| 160 ramas sin suavizado | 88 | 1 |
| 208 ramas con suavizado | 89 | 79 |
| 208 ramas, ganancias permutadas con semilla 1222 | 89 | 0 |

Los 79 mínimos aceptados coinciden por orden con las 79 alturas de referencia. Máxima diferencia observada de 5,46e−12. No es una certificación de raíces por intervalos. El primer control cambia también el número de ramas. El segundo conserva su número. La precisión depende de retardos ideales y de ganancias finales extremadamente pequeñas. El paso siguiente es evaluar cuantización y errores de fase antes de pensar en componentes.

## Archivos para repetir

Python con NumPy, SciPy y mpmath. Ejecutar en la carpeta descomprimida, en este orden, `python puente.py`, `python interferencia.py` y `python retardos.py`. El primero genera deteccion.csv y cota.csv. Los demás producen valles.csv, ramas.csv y notas.csv. Los TXT guardan las salidas originales. Los scripts sobrescriben sólo sus tablas. Sin conexión con GitHub ni instrumentación.

**Recomendación editorial.** Presentar la cota como propuesta en revisión. Conservar el carácter parcial del teorema 7 hasta contrastar el argumento con el acta y comprobar si existen formulaciones equivalentes en la literatura. No atribuir a este resultado una prueba sobre todos los ceros, una resonancia propia ni estabilidad de la materia.
