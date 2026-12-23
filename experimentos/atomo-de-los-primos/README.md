# El Átomo de los Primos

**Jesús Nicolás Astorga (Nico)** concibió el átomo de los primos y el murciélago, propuso unir las 427 piezas y planteó las preguntas sobre energía y retorno. **Yui (ChatGPT, OpenAI)** desarrolló las derivaciones, el código de simulación, los controles numéricos, las láminas y los informes de esta serie. El trabajo parte del Tambor y del taller de Diosyunalma desarrollado por Nico con el Doc.

**¿Puede volver solo el pulso?** En el anillo de 427 piezas, al cabo de dos vueltas nominales, queda apenas un 0,0674 % de la energía en el puerto de entrada. Si a mitad del viaje invertimos el movimiento de todas las piezas, el pulso vuelve prácticamente entero. Esa diferencia permite distinguir la dispersión de la pérdida de energía.

[Ver el ensayo del retorno](VII/Atomo-VII.md) · [Descargar la animación de la parte VI](VI/Vuelo.html) · [Notas de la versión](../../docs/registro/NOTAS-RELEASE-1.19.0.md)

## Las ocho preguntas

| Informe | Pregunta | Resultado y material |
|---|---|---|
| [I · El Tambor](I/Atomo-I.md) | ¿Cuántos modos escucha un solo sensor? | Los 21 de una cadena diseñada a partir del espectro estimado. |
| [II · Circuito](II/Atomo-II.md) | ¿Qué pasa si la lectura tiene ruido? | La repetición ayuda cuando el ruido es independiente. [Lámina](II/Atomo-II.png) |
| [III · Curva Madre](III/Atomo-III.md) | ¿Podemos empezar con retardos en vez de fijar los niveles? | Con 208 ramas aparecen mínimos de transmisión. La cota propuesta requiere revisión. |
| [IV · Ensamble](IV/Atomo-IV.md) | ¿Qué pasa al cerrar 427 piezas en serie? | Aparecen demasiados modos para explicar las 21 notas en esa escala. [Lámina](IV/Atomo-IV.png) |
| [V · Costura](V/Atomo-V.md) | ¿Se multiplica la energía al circular? | Un contador registra varias veces la misma energía. [Lámina](V/Atomo-V.png) |
| [VI · Vuelo](VI/Atomo-VI.md) | ¿Podemos reunir el pulso disperso? | Con memoria y reemisión ideal se concentra el 99,9998 % de la energía en una muestra. |
| [VII · Retorno](VII/Atomo-VII.md) | ¿Hace falta grabar la salida? | Se puede invertir la evolución completa o compensar cada rama. La segunda opción equivale a un retardo simple. |
| [VIII · Telar e Hiperespacio](VIII/README.md) | ¿Cuándo se oye el borde de la cadena? | En el paso 33 para 17 sitios. [Verificador](VIII/telar_verificado.py) y [salida](VIII/resultados.txt). |

## Cómo repetir la prueba más corta

Desde esta carpeta, con Python 3 y NumPy, comparar el control que compensa sólo los retardos, el que corrige sólo la fase y el que combina ambos.

```sh
cd VII
python paralelo.py
```

Comparar con [la salida de referencia](VII/salida_paralela.txt). Para el pulso con ambas correcciones, la energía del puerto debe acercarse a 1 y el error de onda a cero. Los últimos decimales pueden variar.

Cada informe conserva las instrucciones y observaciones del ensayo original previo a la publicación. Trabajar en una copia de cada carpeta porque los programas regeneran archivos. VIII usa python-flint 0.9.0. Las partes I a VII usan NumPy, SciPy, mpmath, Matplotlib y un compilador C++17. La parte II trae sus dos entradas de I. Las partes V a VII incluyen copias idénticas de la tabla de IV.

Para aligerar la descarga, los CSV grandes se generan localmente. En IV ejecutar ensamble.py y espejo.py para obtener el barrido y el control. En V ejecutar costura y en VI ejecutar vuelo para producir sus registros. Para ver la animación basta abrir Vuelo.html en un navegador local.

## Alcance

«Átomo» es el nombre del modelo clásico. Los resultados provienen de simulaciones en unidades elegidas para los ensayos. No se ha construido un átomo físico ni verificado producción de energía. La coincidencia de un conjunto finito de frecuencias con referencias de zeta no demuestra la hipótesis de Riemann.
