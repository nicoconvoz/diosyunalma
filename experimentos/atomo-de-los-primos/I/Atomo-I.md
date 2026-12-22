# Del Tambor a una cadena que se puede escuchar

**Parte I · Laboratorio Diosyunalma · Para Nico y el Doc**

Nico Astorga ideó el átomo de los primos y el murciélago. Esta prueba de Yui (ChatGPT) combina el Tambor del repositorio con una síntesis espectral finita y una lectura en un solo extremo. Es un ensayo exploratorio en unidades adimensionales. No hay medición material ni se reivindica novedad.

## Qué se consiguió

Se golpeó en simulación una cadena de 21 masas iguales, con 21 resortes a un soporte fijo y 20 entre vecinas. Leyendo sólo el desplazamiento de la primera se distinguieron los 21 modos. El cuadrado de la frecuencia angular de cada modo se aproxima a la altura de un cero de zeta. Para comparar con un instrumento en hercios habría que fijar la escala de masa y rigidez y convertir la frecuencia angular. Los números del CSV no son especificaciones de fabricación.

## Auditoría de la base

Ejecuté [el Tambor](https://github.com/nicoconvoz/diosyunalma/blob/main/cmd/eltambor/main.go) y [la manta](https://github.com/nicoconvoz/diosyunalma/blob/main/cmd/blanket/main.go) en Go 1.24.11 con valores predeterminados. El Tambor proyecta el logaritmo del módulo sobre tonos logarítmicos. Reproduje el cociente de medias de amplitudes de 39,6 entre las 19 potencias de primo (incluido exponente uno) y los 20 compuestos restantes de 2 a 40.

| Manta | RMS bruto | RMS tras trasladar los diez niveles | Descensos de x(V) en 6684 intervalos |
|---|---:|---:|---:|
| Suave | 0,797 | 0,572 | 0 |
| Con arrugas de ancho 0,6 | 1,128 | 1,075 | 1110 |

El desplazamiento se ajusta con las mismas diez notas. La segunda opción además introduce esas notas en la densidad. Inserté un contador de xs[i] < xs[i−1] tras construir la tabla. La búsqueda binaria presupone orden creciente. Con 1110 descensos, la inversión deja de estar justificada. Esto invalida esa comparación como prueba contra las arrugas. No prueba que sea la única causa del error. Recomiendo comprobar monotonía antes de invertir y, si falla, detener esa rama o modelar varias ramas explícitamente.

## Qué papel juegan los [teoremas del taller](https://github.com/nicoconvoz/diosyunalma/blob/main/docs/teoremas/TEOREMAS.md)

Leí sus enunciados, sin certificar aquí las demostraciones. Astorga, DYN y Diosyunalma tratan la detección de cuartetos fuera de la recta bajo hipótesis, su interacción y la profundidad de la ruptura en los coeficientes de Li. El Río, Trinidad y Cielo describen ese paisaje. La estabilidad mecánica pide otro cálculo. El Punto Medio trata anclas de primos impares. La Curva Madre da un modelo local de la espiral con amplitud congelada y fase linealizada. El Siete trata propiedades aritméticas. Ninguno se usó como garantía de que los modos sean materia. Una matriz simétrica ya impone niveles reales por construcción y no puede decidir la hipótesis de Riemann.

## Cómo se tejió

1. Generé los tonos log(n) para n = p^k hasta un corte M. Usé pesos log(p)/√n con ventana de Hann en log n. Es una aproximación de densidad inspirada en la fórmula explícita. Al pasar del logaritmo a su derivada aparece el factor log(n) y log(n)/k = log(p). Se calculan los pesos teóricos desde los primos, sin reutilizar amplitudes medidas por el Tambor.
2. En 10 ≤ t < 80, paso 0,01, sumé el fondo digamma local y la corrección de los polos y resté los cosenos ponderados divididos por π. El fondo local aproxima al suavizado. El código especifica el núcleo, la prominencia mínima y la interpolación parabólica. Las referencias de mpmath entran después de detectar los picos. No fue una prueba ciega registrada. Al principio esperaba 20 niveles y corregí el tamaño de la tabla al observar 21 y verificar el conteo.
3. Con M = 59 aparecen 19 picos. Con 1000, 10 000 y 100 000 aparecen 21. El RMS de los primeros diez respecto de mpmath baja de 0,00321 a 0,000767 y 0,000178 en esos últimos tres cortes. Una permutación de pesos con semilla 42 dio 120 picos. Ese control ilustra la importancia de la asignación, sin estimar significación estadística.
4. Usé los 21 picos de M = 100 000 para diseñar una matriz de Jacobi por ortogonalización QR, dando el mismo peso a cada modo en el extremo. Es una síntesis deliberada. El error máximo de la matriz frente a los picos fue 2,44 × 10⁻¹¹. Frente a las referencias fue 0,001133 como cota redondeada, RMS 0,00034945. La síntesis no es una segunda predicción.
5. Alternar signos de las coordenadas conserva el espectro y deja acoplamientos −g. Para diagonal b, cada anclaje vale bᵢ − gᵢ₋₁ − gᵢ con enlaces exteriores nulos. El menor vale 8,8842. La energía potencial es la mitad de la suma de cada anclaje por su desplazamiento al cuadrado y cada enlace por la diferencia de desplazamientos al cuadrado. Es positiva para todo desplazamiento no nulo. Con masas positivas y sin excitación externa las oscilaciones ideales permanecen acotadas. Sin rozamiento no decaen.
6. Desplacé sólo la masa 1 una unidad y solté desde reposo. Integré por diferencias centrales con paso 0,02. El lector usa sólo la primera coordenada, ventana de Hann, FFT con relleno de ceros, prominencia del 10 % del máximo y corrección de dispersión del integrador. Es una adaptación de la escucha corta y larga. No se ejecutó el caminante de Hiperespacio sobre el grafo.

| Duración | Modos resueltos | Máximo error de ω² respecto de mpmath |
|---:|---:|---:|
| 32 | 7 | — |
| 64 | 15 | — |
| 128 | 19 | — |
| 256 | 21 | 0,004990 |
| 512 | 21 | 0,000926 |

A 512 el error máximo de lectura respecto de la propia cadena fue 0,000300. El menor error frente a mpmath en esa lectura puede deberse a compensación entre errores.

## Lo que falta para el banco físico

Perturbé independientemente todas las rigideces con ruido uniforme, 1000 cadenas por tolerancia. El peor error absoluto de nivel frente a las referencias llegó a 0,04193 para ±0,1 % y 0,49577 para ±1 %. Se midieron autovalores en esta prueba. Falta probar la lectura con rozamiento, ruido del sensor y variación de masas. Una oscilación acotada puede perder afinación. La siguiente prueba útil es fijar antes de correr la tolerancia de lectura y separar modos con ruido y pérdidas desde un solo sensor.

## Reproducción

Descomprimir y ejecutar `python tambor.py` en una carpeta de trabajo. Versiones usadas: NumPy 2.3.5, SciPy 1.17.0 y mpmath 1.3.0. El script regenera los CSV. En resortes.csv la última rigidez al siguiente vale cero por ser el extremo. En cadena.csv las dos primeras columnas describen sitios y las dos últimas listan espectros ordenados, sin asignar un modo a cada sitio. eco.csv compara la escucha de 512 con las referencias. Se incluyen las salidas originales de Go y del ensayo Python.
