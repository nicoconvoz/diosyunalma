# Átomo VII · ¿Puede volver solo el pulso?

Nico Astorga y Yui (ChatGPT) · Ensayo numérico del modelo clásico de 427 piezas. No se construyó hardware. Los resultados son exploratorios.

## 1. El anillo de la parte V

Se usó piezas.csv con los retardos log(p) redondeados a múltiplos de 1/32 y una muestra de retorno. T = 93.660 pasos es una vuelta nominal. La energía es la suma de módulos al cuadrado en el enlace y en todas las colas internas.

La evolución completa de un paso U es unitaria. Cada acoplador es una rotación, cada giro tiene módulo uno y cada movimiento de la cola es una permutación. Para invertirla se deshacen las colas, se conjugan los giros y se aplica la transpuesta de cada acoplador en orden inverso. La regla periódica usa U durante T pasos y U† durante los T siguientes. El contador vuelve a cero a los 187.320 pasos.

    (U†)^T U^T = I

Aquí T en el exponente indica potencia. El retorno es una consecuencia del diseño. Se necesita un contador de fase del ciclo y control reversible de todas las piezas. No se graba el eco. El código conserva una copia del estado inicial para calcular el error final. La evolución nunca la consulta.

| Ensayo con pulso | Energía en el enlace al completar 2T |
|---|---:|
| Evolución libre | 0,067355 % |
| Conjugar sólo la muestra del enlace en T | 0,429684 % |
| Invertir todas las piezas en T | ≈100 % |

El 7,10 % de la parte VI es el mayor pico libre observado, distinto del valor puntual en 2T. Al llegar a T, el 92,899 % de la energía seguía distribuida en los anillos. El retorno completo tuvo error de norma 6,52 × 10⁻¹⁵ para un pulso y 6,94 × 10⁻¹⁵ para un estado complejo aleatorio de toda la red. También se repitió el pulso a resolución 16. Con sesgo de 0,1 radianes por giro inverso vuelve el 97,61 % de energía al enlace pero el error de forma y fase es grande. Recuperar energía en el sitio no basta para recuperar la fase.

## 2. Ensamble paralelo fijo

Se cambiaron las conexiones. Las 427 rotaciones son las del archivo de piezas. Un distribuidor ortogonal H de Householder reparte el pulso de entrada entre 427 ramas con amplitud 1/√427. Para el primer vector de base e y el vector uniforme unitario b se toma u=(e−b)/‖e−b‖ y H=I−2uuᵀ. Así He=b y H²=I.

La rama p aplica su rotación z_p y el retardo d_p = redondeo(128 log p). Se añade una rotación inversa fija y un tramo de duración D−d_p, donde D=1+máximo d_p. Al recombinar con H, el operador neto sobre cualquier señal de entrada es

    H diag(conj(z_p) z_p) H = I

con retardo común D. Cada camino conserva la energía. El pulso de una muestra y una señal compleja aleatoria de 97 muestras volvieron al puerto principal con errores de norma de 6,55 × 10⁻¹⁵ y 1,32 × 10⁻¹⁵. Para el pulso, compensar sólo los retardos reunió 73,19 % en el puerto y compensar sólo los giros reunió 0,47 %, integrando toda la salida. Se contabilizaron las demás salidas.

Esta versión no usa reloj de inversión ni registro externo. Los tramos de retardo almacenan señal en tránsito. Requiere una red ideal, con parámetros conocidos y compensadores hechos para cada pieza. Al cancelarse los rasgos aritméticos, el exterior sólo ve un retardo común. Si se cierra el puerto sin otra transformación, surgen resonancias equiespaciadas. No es el espectro buscado. La versión de reloj también fuerza la recurrencia de cualquier red unitaria reversible. Ninguna prueba demuestra un átomo físico ni una afirmación sobre Riemann. El balance ideal de señal no estima el costo de un controlador material.

## Repetición

Desde la carpeta descomprimida con C++17 y Python con NumPy:

    g++ -O3 -std=c++17 retorno.cpp -o retorno
    ./retorno
    python paralelo.py

El archivo resultados.txt registra el anillo y salida_paralela.txt la red fija. No se usó una tabla de ceros.
