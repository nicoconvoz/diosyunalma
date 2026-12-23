"""Telar e Hiperespacio | Auditoría finita por intervalos, 23 de diciembre de 2026.
Proyecto de Jesús Nicolás Astorga. Adaptación y verificación con Yui (ChatGPT).
Instalar con python -m pip install python-flint==0.9.0
Ejecutar con python telar_verificado.py (sin -O).

Alcance. No usa alturas ni la hipótesis de Riemann. Evalúa la serie regularizada
de zeta en 1 mediante Arb. Esto no certifica la implementación anterior ni
audita internamente la biblioteca. No es una formalización en Lean.

Sea g(z)=xi'(1+z)/xi(1+z). Sustituir z=w/(1-w) da los coeficientes c_k
para k>=1. Se duplica el término constante para definir c_0. Si r_k=c_k/c_0,
el funcional M(T_k)=r_k en la base de Chebyshev determina M(x^k)=mu[k]
por la expansión binomial de cos(theta)^k. Los polinomios mónicos ortogonales
p_i se normalizan por p_i(1). La multiplicación por x en esta base da las
filas de la matriz P. Suman 1 exactamente por evaluación en x=1. Se conserva
el enlace de vuelta y se cierra la última fila con la probabilidad restante.
El cálculo comprueba signos mediante intervalos de 4096 bits. Los primeros
2d momentos coinciden por localidad. En hasta 2d pasos un camino de vuelta
puede tocar el borde d pero no usar su bucle. Las filas anteriores y el
enlace de regreso coinciden con los de la recurrencia sin cerrar. La misma
identidad vale para T_k por linealidad. Incluir cero en el intervalo de
error sólo prueba compatibilidad numérica. Para el paso 2d+1 el intervalo
excluye cero. Los errores son absolutos en unidades de c_0.
"""
if not __debug__:
    raise RuntimeError("Ejecutar sin -O para activar las comprobaciones")
from flint import arb,arb_series as S,ctx
from math import comb
ctx.prec=4096
ctx.cap=515
z=S([0,1]);s=1+z
u=(1+z*s.zeta(deflate=True)).log()+(1+s/2).lgamma()-s*arb.pi().log()/2
g=u.derivative()
c=[2*g[0]]+[sum((g[j]*comb(k-1,j-1) for j in range(1,k+1)),arb(0)) for k in range(1,513)]
r=[v/c[0] for v in c]
assert all(abs(x)<1 for x in r[1:])
print('c0',c[0].str(20), 'r512',r[-1].str(20))
mu=[sum(comb(k,j)*r[abs(k-2*j)] for j in range(k+1))/2**k for k in range(33)]
def ip(p,q,k=0):return sum(x*y*mu[i+j+k] for i,x in enumerate(p) for j,y in enumerate(q))
p=[arb(1)];prev=[];b=arb(0);rows=[]
for i in range(17):
 norm=ip(p,p)
 assert norm>0
 lower=b*sum(prev)/sum(p) if i else arb(0)
 if i:assert lower>0
 if i in [4,8,12,16]:
  assert 1-lower>0
  A=rows+[(lower,1-lower,arb(0))]
  def step(x):return [l*x[j-1]+d*x[j]+h*x[(j+1)%len(x)] for j,(l,d,h) in enumerate(A)]
  x=[arb(1)]+[arb(0)]*i;y=step(x);errs=[]
  for j in range(1,513):
   err=abs(y[0]-r[j]);errs.append(err)
   if j<=2*i:assert err.contains(0)
   if j==2*i+1:assert err>0
   x,y=y,[2*f-v for f,v in zip(step(y),x)]
  print(i+1, 'first',errs[2*i].str(10),'max',max(e.upper() for e in errs).str(12),'512',errs[-1].str(12))
  if i==16:assert all(e<arb('8.21e-32') for e in errs)
 if i==16:break
 diag=ip(p,p,1)/norm
 upper=1-diag-lower
 assert diag>0 and upper>0
 rows.append((lower,diag,upper))
 q=[arb(0)]+p
 for j,v in enumerate(p):q[j]-=diag*v
 for j,v in enumerate(prev):q[j]-=b*v
 b=ip(q,q)/norm
 prev,p=p,q
