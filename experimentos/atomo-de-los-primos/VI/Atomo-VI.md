# Átomo VI · El vuelo del murciélago

**Nico Astorga** propuso recuperar el pulso en el ensamble de 427 piezas. **Yui (ChatGPT)** realizó la simulación y el análisis. Tiempo y energía en unidades del modelo.

## Dos vuelos

En el lazo libre se realimenta directamente la salida, con un paso de retorno. En 10,5 vueltas nominales a 32 pasos por unidad, el pico posterior a la entrada reunió 0,0710093164 del pulso unitario. Esa ventana no excluye recurrencias posteriores.

En el ensayo asistido se abre el enlace, se inyecta una única muestra de amplitud uno y se conserva el registro complejo h de la salida. La memoria se detiene al acumular al menos 0,999999 de energía. Sin borrar el estado interno de los anillos se devuelve por la entrada el registro en orden inverso, conjugando cada muestra. Es una medida en una sola salida con acceso a la entrada para el reenvío. No se invierten las 427 máquinas ni se leen sus estados para decidir qué enviar. El observador conoce la energía inicial.

## Por qué se concentra

Si N es la longitud del registro y u[j] = conjugado(h[N−1−j]), la contribución del reenvío a la salida en N−1 es la suma de |h[j]|². Es la autocorrelación en el centro, un filtro adaptado. El residuo de la primera pasada añade h[2N−1] en ese instante. En la prueba fina la amplitud total allí fue 0,99999900076739 con componente imaginaria menor de 2 × 10⁻¹⁶ en valor absoluto. La energía es el módulo al cuadrado. La recuperación requiere un canal lineal estable que no cambie entre pasadas. Es un pulso de prueba de una muestra, no una garantía para mensajes arbitrarios.

## Pruebas de control

Pico máximo de energía como porcentaje de la entrada durante 2N pasos desde el inicio del reenvío. Se incluyó el tiempo posterior a terminar la reproducción. Sin esa extensión se perdían picos tardíos de los controles. Cada control parte del mismo estado en simulaciones separadas.

| Reproducción | 16 pasos por unidad | 32 pasos por unidad |
|---|---:|---:|
| Misma secuencia | 1,247 % | 0,582 % |
| Sólo orden inverso | 1,260 % | 0,748 % |
| Sólo conjugación | 2,268 % | 2,215 % |
| Ambas operaciones | 99,999802 % | 99,999800 % |
| Ambas con cuatro fases posibles | 79,918 % | 80,709 % |
| Ambas con dieciséis fases posibles | 98,745 % | 98,656 % |

La resolución fina guardó 99.768 muestras. Con umbrales menores el último paquete puede exceder el umbral. Al guardar 54,56 %, 90,08 % y 99,00 % se recuperaron en el foco 29,76 %, 81,15 % y 98,02 %. La precisión de fase se limitó sólo en el reenvío y se conservaron las amplitudes.

## Balance y límites

El registro se reutiliza una vez sin amplificación. En el ensayo asistido la suma de energía remitida coincide con la capturada. Tras el reenvío se compara energía de salida más energía interna contra uno. El mayor error de ese balance fue menor de 3 × 10⁻¹⁴. La memoria, la conmutación y el control son ideales. Un equipo real también necesita energía para medir y reproducir. La focalización constituye una recuperación asistida en una red matemática. No implica creación de energía ni prueba un átomo físico o la hipótesis de Riemann.

## Reproducción

En la carpeta extraída, compilar con C++17 mediante `g++ -std=c++17 -O3 vuelo.cpp -o vuelo` y ejecutar `./vuelo`. Se necesita piezas.csv del Átomo IV, incluido en el paquete. Se regenera ondas.csv. Ejecutar `python vista.py` con NumPy para regenerar Vuelo.html. La animación muestra dos ventanas centradas por separado en cada máximo. El murciélago es una guía visual. Los modos 0 a 5 del registro corresponden al orden de la tabla.
