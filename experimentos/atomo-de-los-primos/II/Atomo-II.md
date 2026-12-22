# Átomo II · El Tambor eléctrico y el murciélago

**Laboratorio Diosyunalma** · Idea del átomo y del murciélago de Nico Astorga. Traducción al circuito y ensayos numéricos de Yui (ChatGPT). Informe para Nico y el Doc.

## Resultado

Una cadena eléctrica pasiva reproduce el espectro finito diseñado en la parte I. Con pérdidas altas, una lectura que acumula pulsos hasta obtener dos listas estables recuperó las 21 frecuencias en 100 de 100 circuitos simulados. En cada caso el error relativo máximo respecto del circuito fue ≤0,25 %. El resultado depende de que el circuito y el instante de disparo se repitan y el ruido cambie independientemente. Es un análogo clásico. No se fabricó un dispositivo ni se demostró la existencia de un átomo material nuevo.

## De los resortes a las bobinas

Cada nodo tiene un capacitor C₀ = 100 nF a tierra y una bobina de anclaje a tierra. Otras 20 bobinas unen vecinos. Cada bobina lleva una resistencia en serie. Para cada rigidez k de la parte I se toma L = 1/[(2π f₀)² C₀ k], con f₀ = 1000 Hz. Las 41 inductancias nominales van de 4,767 a 57,907 mH. Para una altura γ la frecuencia objetivo es f₀√γ. El intervalo es 3759,62 a 8907,15 Hz con separación mínima de 82,37 Hz. El mayor error ideal es 0,06446 Hz frente a la referencia de la parte I. Estos valores definen una simulación, sin selección de componentes comerciales.

Sea B la matriz de incidencia de bobinas, con la tierra omitida. C, L y R son diagonales. La evolución sigue

    C v' = −B i
    L i' = Bᵀ v − R i

Sin pérdidas, C v'' = −B L⁻¹ Bᵀ v. Al dividir por C₀ se reproduce la matriz de resortes multiplicada por (2π f₀)². La energía E = (vᵀCv + iᵀLi)/2 satisface E' = −iᵀRi ≤ 0. Con R positiva y una rama a tierra por nodo, mantener i = 0 exige v = 0. La cadena es disipativa y vuelve al reposo. Esto no garantiza la afinación.

## Cómo se escucha

Sólo el primer capacitor empieza cargado a 1 V. Se registran 720 muestras de su propio voltaje a 24 kHz, durante 30 ms. El simulador usa los modos del sistema lineal. Un segundo cálculo en voltajes y corrientes por integración DOP853 concordó hasta 2,59 × 10⁻¹⁰ V de diferencia máxima en el caso nominal Q = 100. El archivo atomo.cir es una descripción SPICE de ese caso, sin ruido ni tolerancias. No se ejecutó en SPICE.

El lector recibe únicamente la serie. Se comparó una FFT con ventana Hann y prominencia del 5 % con un lápiz matricial que estima oscilaciones amortiguadas. Este último usa una matriz de Hankel de 193 filas, conserva valores singulares mayores que cuatro veces la mediana y filtra polos crecientes según el margen del código. Ambos buscan entre 3 y 9,5 kHz. Son elecciones exploratorias. Referencia del método de lectura [Hua y Sarkar, 1990](https://doi.org/10.1109/29.56027).

El lector desconoce las frecuencias objetivo. La parada adaptativa sí conoce que se esperan 21 modos. Para puntuar se exigen exactamente 21, ordenadas, y error relativo ≤0,25 % en cada una. El valor inf en los CSV indica conteo diferente. Se comparan por separado la lectura con los polos oscilatorios amortiguados y estos polos con las notas objetivo.

## Un pulso por circuito

Se variaron L y C de manera uniforme e independiente dentro de la tolerancia. Cada R se tomó de 2π·7000·L nominal/Q y se varió ±20 %. Q es una referencia de bobina a 7 kHz, no el Q individual de cada modo. Ruido blanco gaussiano de 100 µV RMS. Cada fila contiene 100 circuitos distintos.

| Q | Tolerancia L y C | FFT frente al circuito | Lápiz frente al circuito | Lápiz frente al objetivo |
|---:|---:|---:|---:|---:|
|25|±0,1 %|0|0|0|
|50|±0,1 %|2|100|100|
|100|±0,1 %|100|100|100|
|200|±0,1 %|100|100|100|
|400|±0,1 %|100|100|100|
|100|±1 %|76|100|61|

En la última fila el lector oyó bien los 100 circuitos. Sólo 61 estaban afinados dentro de la tolerancia. Más pulsos no corrigen una bobina mal ajustada.

Control en un circuito Q = 100, ±0,1 %. Al desconectar el enlace tras el nodo 1, 7, 12 o 18, el lápiz contó respectivamente 1, 7, 12 y 18 modos. Sólo ruido produjo cero en un ensayo. No se generaliza a todos los cortes y ruidos.

## Cómo se rescató Q = 25

Con ±0,1 % se hicieron tres series independientes de 100 circuitos. Las lecturas sucesivas de un mismo circuito comparten los pulsos previos.

1. En ventanas de 30 ms, para 1, 4, 16, 64 y 256 pulsos promediados se recuperaron las 21 frecuencias del circuito dentro de tolerancia en 0, 0, 0, 1 y 81 casos. La mediana de conteo subió de 17 a 21. Contar bien y medir bien son pruebas distintas.
2. Acortar a 10 ms y reducir la matriz a 121 filas dejó sólo 4 aciertos con 256 pulsos. Se cambiaron dos parámetros, por lo que no se atribuye el descenso a uno solo.
3. Con 30 ms, evaluar tras 64, 128, 256, 512, 1024 y 2048 pulsos acumulados. Aceptar si dos lecturas consecutivas dan 21 y cada frecuencia cambia como máximo 0,10 % frente a la anterior. Si no se cumple al llegar al tope, declarar inconcluso. La suma de ruido independiente se simuló por su distribución gaussiana equivalente.

| Pulsos al parar | Circuitos |
|---:|---:|
|256|21|
|512|58|
|1024|20|
|2048|1|

Los 100 aceptados pasaron tanto frente al circuito como frente al objetivo. Promedio de 576 pulsos, 17,28 s de registro sin contar preparación ni reinicio. Son 71,875 % menos pulsos que usar siempre el tope. No demuestra que 576 sea óptimo ni que las dos lecturas sean estadísticamente independientes.

## Para repetir y para intentar romperlo

En la carpeta descomprimida, usar Python con NumPy, SciPy y Matplotlib. Ejecutar en orden circuito.py, repeticion.py, corto.py, adaptativo.py, verificar.py y lamina.py. corto.py importa temprano.py. Los scripts vuelven a escribir los datos derivados. Semillas 521, 2312, 2313 y 2314. resortes.csv y eco.csv son las entradas de la parte I.

Faltan impedancia del sensor, capacitancias parásitas, acoplamiento magnético, ruido persistente, deriva térmica y variación del disparo. La próxima prueba debe ocultar también el número de modos y añadir una interferencia fija. Dos lecturas pueden coincidir aunque ambas estén equivocadas. No conviene comprar piezas con estos datos solos.
