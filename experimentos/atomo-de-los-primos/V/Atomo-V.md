# Átomo V · La costura del medio

Nico Astorga propuso comprobar si el ensamble genera energía. Yui (ChatGPT) simuló la circulación, la división y el reencuentro en las 427 secciones de Átomo IV. Es un modelo de ondas, sin medición física.

## Qué se contó

Se inicia el enlace de retorno con una sola muestra de amplitud 1 y todos los anillos vacíos. En cada muestra se calcula la energía como suma de los módulos al cuadrado. El contador de paso F acumula la energía que llega a la costura sin retirarla. El inventario E incluye todas las muestras guardadas en los retardos y en el enlace de retorno. Se suma directamente ese inventario en los puntos de control del CSV, sin calcularlo por diferencia ni renormalizarlo.

Cada sección conserva energía por la identidad r²+k²=1 y un giro de módulo uno. Para simular el retorno en el tiempo añadí un enlace de una muestra a la salida, a diferencia del cierre instantáneo de la parte IV. Los retardos log(p) se redondean al múltiplo de 1/16 más cercano, con repetición a 1/32 para el caso sin pérdidas. Una vuelta nominal es la suma de retardos redondeados y el enlace. La señal se dispersa, así que no toda su energía cruza al mismo instante. Se detuvo el cálculo tras unas 10,5 vueltas nominales.

## Qué pasa en el medio

Si llega amplitud u, se envía A=u/√2 y B=exp(iφ)u/√2. Cada rama recibe media energía. Se reúnen por un acoplador con dos salidas:

    retorno = (A+B)/√2          lateral = (A−B)/√2

Las fracciones de energía son cos²(φ/2) y sin²(φ/2). En fase vuelve todo. En oposición sale todo por el lateral. En un cuarto de vuelta se reparte por igual. El experimento escoge esta ley explícitamente. No deriva la ley de la recta crítica.

| Ensayo | Dentro | Retirada o lateral | Aporte después del inicio |
|---|---:|---:|---:|
| En fase, resolución 32 | 1,000000 | 0 | 0 |
| Cuarto de vuelta | 0,000977 | 0,999023 | 0 |
| En oposición | ≈0 | 1,000000 | 0 |
| Retiro del 10 % de cada cruce | 0,348662 | 0,651338 | 0 |
| Ganancia artificial de energía ×2 al cruzar | 1025,242252 | 0 | 1024,242252 |

En el último control, el programa multiplica la amplitud por √2 y registra como aporte la energía añadida por esa instrucción. Es un control de contabilidad, sin fuente física implementada. El balance es E + lateral + retirada = 1 + aporte. En los cuatro modelos pasivos el máximo residuo absoluto observado en los puntos de control fue inferior a 9 × 10⁻¹⁴.

## La diferencia entre repetirse y producir

En fase, F alcanzó 10,0003007581 con E=1. El contador puede crecer aunque el inventario sea constante. Al extraer el 10 % de la energía en cada cruce se cumple E=1−0,1F. Con F=6,51337711469 se obtienen los valores de la tabla. No se repuso la energía retirada. La conservación no implica que vuelva la forma original del pulso. En la resolución 32 el máximo de energía que volvió a ocupar la única muestra inicial fue 0,07101 en el intervalo observado.

El balance descarta ganancia neta en este modelo pasivo por construcción. No determina los mecanismos de un material desconocido ni prueba una afirmación sobre la hipótesis de Riemann.

## Cómo reproducir

Desde la carpeta descomprimida, ejecutar con C++17 y Python con NumPy y Matplotlib:

    g++ -std=c++17 -O3 costura.cpp -o costura
    ./costura
    python lamina.py

piezas.csv procede del ensamble IV. Los demás CSV son registros de los ensayos. La columna retorno_al_pulso indica la energía del enlace en cada punto guardado, mientras que retornoMax en resultados.txt se toma en cada paso después del inicial.
