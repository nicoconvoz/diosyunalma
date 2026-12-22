# Átomo IV · Fórmula de ensamble para 427 máquinas

**Laboratorio Diosyunalma · Informe para Nico y el Doc**  
Jesús Nicolás Astorga propuso el átomo, el murciélago y la unión de las máquinas del Mar Chiquito. Yui (ChatGPT) desarrolló y probó este ensamble. Es un modelo matemático de ondas, sin realización de laboratorio ni reivindicación de prioridad.

**Veredicto.** El ensamble abierto transmite un pulso y conserva la energía incluyendo la salida. El retardo de grupo separa períodos de primos, aunque los ángulos locales cambian sus coeficientes. El cierre sencillo produce demasiados modos. La cota inferior de esta nota descarta esta familia de cierres como solución al espectro pedido. No descarta otras arquitecturas.

## 1 · Entrada y alcance

Se siguió [el código del Vínculo](https://github.com/nicoconvoz/diosyunalma/blob/main/cmd/vinculo/main.go) y la pregunta del [acta de la Máquina](https://github.com/nicoconvoz/diosyunalma/blob/main/docs/atomo/MAQUINA-FASE3-ACTA.md). Se regeneraron los 427 pares (p,a) con los primos entre 5 y 3000 salvo 31. Faltan por construcción 2, 3 y 31. El producto final es finito e incompleto.

No entró una tabla de ceros en la definición ni en los programas. El intervalo (10,80] y su cuenta de 21 se conocían de la parte I y se usan para comparar. Los retardos log p y los coeficientes r = 1/√p son elecciones de diseño inspiradas por el pliego. No emergieron del montaje. El archivo plan.txt registra la primera decisión de trabajo, sin sello externo. La versión con espejo y el cierre se analizaron después de ver el primer resultado. No se certifica R6.

## 2 · Un mismo idioma para las piezas

Para una pieza, Q(x,y)=x²+a xy+p y². Sean

    M = [[0, −p], [1, a]],    U=M/√p,
    B = [[1,a/2], [0,√(p−a²/4)]].

El código verifica con enteros Mᵀ G M=pG para G=2BᵀB=[[2,a],[a,2p]], y 4p>a². Así Q(v)=‖Bv‖² y Q(Uv)=Q(v). Es crucial la elección de coordenadas. U no suele ser ortogonal en la métrica euclídea original. En las coordenadas Bv, BUB⁻¹ es una rotación. Al representar dos componentes reales mediante un complejo, esa rotación multiplica por

    z_p = (a + i√(4p−a²))/(2√p),    |z_p|=1.

El caso p=101 dio a=−3. Se cumplieron las 427 identidades locales.

## 3 · Fórmula madre propuesta

Ordenar los primos de menor a mayor. En cada sección, u es la señal entrante, v la saliente, x la interna que llega al acoplador e y la que vuelve al anillo. Elegir r=1/√p y k=√(1−r²).

    v = r u − k x,        y = k u + r x,
    x(τ+log p) = z_p y(τ),       u_siguiente = v.

Por ortogonalidad, |v|²+|y|²=|u|²+|x|². Al sumar por secciones se cancelan los puertos intermedios. Al integrar en tiempo hay que contar también la energía todavía en los retardos. Se parte de anillos vacíos. Con ambos extremos abiertos la energía almacenada puede salir. No hay disipación interna en este modelo.

Para una dependencia temporal exp(i t τ), t es frecuencia angular adimensional. Poner w_p=z_p exp(−i t log p). Eliminar x,y da la fórmula de transmisión de la cascada

    H(t) = ∏_p (r_p − w_p)/(1 − r_p w_p).

Cada factor tiene módulo uno para t real. El orden de las piezas afecta lo que se ve dentro, pero el producto escalar externo es conmutativo. La salida abierta no tiene valles de amplitud. Una medida de potencia estacionaria por sí sola no ve la estructura.

## 4 · Qué escucha el murciélago

El lector usa el retardo de grupo, es decir, menos la derivada de la fase continua. La derivada logarítmica de un producto es una suma. Por la serie geométrica,

    D(t) = −Im(H′/H)
         = Σ_p log(p) (1−r_p²)/|1−r_p w_p|²
         = Σ_p log(p) [1+2 Σ_{j≥1} r_p^j cos(j(arg z_p − t log p))].

Sólo aparecen múltiplos de log p en D. Esta propiedad pertenece a la lectura y a la conexión elegidas. No se eliminaron todos los caminos mixtos del aparato. Para comprobarlo se analizaron dos fases independientes en una malla de 256 × 256, piezas 5 y 7. El módulo del coeficiente mixto (1,1) dio 0,685714 en la transmisión, 1,24 × 10⁻¹⁷ en D y 0,912591 en el retardo al añadir una etapa de retorno de amplitud 1/3. Son observables con escalas distintas. Lo relevante es presencia o ausencia del término. El retorno de 1/3 es un control distinto del cierre total de la sección 6.

## 5 · Ensayos y espejo

* En 128 rondas iguales el error energético máximo fue 3,11 × 10⁻¹⁵. Sólo 161 piezas superaron amplitud 10⁻⁸ en esa ventana. Se extendió el pulso con retardos individuales para examinar la salida final.
* Con cada log p redondeado al múltiplo de 1/128 más próximo, la salida integrada tras 427 secciones fue 0,999999999999992 y el peor error de balance por sección, 1,18 × 10⁻¹⁴. Al pasar de 64 a 128 pasos por unidad, la mediana de llegada pasó de 2927,25 a 2927,1484. La forma detallada depende del redondeo. La prueba de energía no requiere que las mallas tengan iguales interferencias.
* El barrido analítico usa retardos sin redondear. En 4001 frecuencias de 0 a 200, la desviación máxima de |H| respecto de 1 fue 8,89 × 10⁻¹⁵. La serie de 48 armónicos y la derivada coincidieron con error máximo de 1,09 × 10⁻¹⁵ relativo al fondo Σ log p. Ninguna fase fundamental propia coincidió con la fase cero pedida en la comparación.

**Control posterior.** Sea J=diag(1,−1) en coordenadas B. Para una rotación A, AJAJ=I. Se aplica a las dos componentes internas, dejando el tiempo de tránsito total log p. En números reales el error máximo de esa identidad fue 6,67 × 10⁻¹⁶. Ya no interviene el ángulo de la pieza. Permutar los ángulos antes de compensarlos tampoco cambia el resultado fuera del redondeo. Se recuperan los coeficientes sin giro sacrificando la información de a_p.

En esta variante, con Z_P(t)=∏(1−r_p exp(−it log p))⁻¹ y L=Σ log p,

    H₀(t) = (−1)^427 exp(−it L) Z_P(t)/conj(Z_P(t)).

Es factorización directa de cada término. La comparación numérica dio error máximo 6,55 × 10⁻¹¹. No se identifica el producto finito con ζ en la recta crítica.

## 6 · Por qué falla el cierre sencillo

Exigimos H(t)=exp(iφ) con φ constante. Cada cruce de la fase continua con φ módulo 2π es un modo de esta condición de cierre. Como r<1 los denominadores no se anulan sobre el eje real y la línea determina el estado de cada sección. La fase es estrictamente decreciente. Una expresión continua es

    Φ(t)=427π + Σ arg(z_p) − tL − 2 Σ arg(1−r_p w_p).

El último argumento se puede evaluar en la rama principal porque su parte real es positiva. El número de cruces en (A,B] es

    floor((Φ(A)−φ)/(2π)) − floor((Φ(B)−φ)/(2π)).

El conteo no depende de resolver miles de picos con una malla gruesa. Para φ=0 da 32.611 con los giros originales y 32.610 tras compensar. Se verificaron también cinco raíces del segundo caso. Son cálculos numéricos en doble precisión.

**Cota independiente de los giros.** Puesto que |1−r_p w_p| ≤ 1+r_p,

    D(t) ≥ Σ_p log(p) (1−r_p)/(1+r_p) = D_min.
    N(A,B] ≥ floor((B−A) D_min/(2π)).

D_min ≈ 2736,4225. En (10,80] la cota da 30.486. Incluso sin confiar en los decimales, p≥5 implica log p>1 y r_p<1/2, así que D_min>427/3. Eso solo ya fuerza más de 1500 cruces. Las 21 notas buscadas son incompatibles con este cierre en la escala elegida. Cambiar la escala de tiempo también cambiaría los retardos log p.

El resultado vale para la conexión en serie, los retardos, los módulos de acoplamiento y un cierre de fase constante. No prueba que toda unión posible falle. Para una conexión alternativa conviene calcular primero cuánta fase acumula en el intervalo y si sus ecos sobreviven al cambio. Un siguiente ensayo razonable sería un conjunto de ramas en paralelo con entradas y salidas comunes, contando también los modos invisibles desde la salida.

## Reproducción

Con Python 3, NumPy, SciPy y Matplotlib, ejecutar en orden ensamble.py, espejo.py, control.py y lamina.py. Se regeneran las tablas y la lámina en la carpeta del código. Los archivos de pulso son extensos y se generan al ejecutar. Se incluyen los resultados resumidos, la tabla de piezas, el barrido y el control del producto. No se requieren credenciales ni datos de ceros. No hay especificación para fabricar hardware.
