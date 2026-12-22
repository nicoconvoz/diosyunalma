"""Red de dos cuadraturas. Las ramas secundarias se conservan en la medición."""
import numpy as np
from pathlib import Path
p,a,L,ang,r,k=np.loadtxt(Path(__file__).with_name('piezas.csv'),delimiter=',',skiprows=1).T
m=len(p)
z=np.exp(1j*ang)
e=np.zeros(m); e[0]=1
b=np.ones(m)/np.sqrt(m)
u=(e-b)/np.linalg.norm(e-b)
def reunir(x):
    return x-2*u[:,None]*(u@x)[None,:]
rng=np.random.default_rng(427)
for nombre,x in [('pulso',np.array([1+0j])),('señal compleja',rng.normal(size=97)+1j*rng.normal(size=97))]:
    x=x/np.linalg.norm(x)
    d=np.rint(128*L).astype(int)
    D=max(d)+1
    for fase,tiempo in [(False,True),(True,False),(True,True)]:
        estado=np.zeros((m,D+len(x)),complex)
        ida=z[:,None]*reunir(e[:,None]*x[None,:])
        for j in range(m):
            llegada=d[j]+(D-d[j] if tiempo else 0)
            vuelta=np.conj(z[j]) if fase else 1
            estado[j,llegada:llegada+len(x)]=vuelta*ida[j]
        salida=reunir(estado)
        print(nombre,'fase',fase,'retardos',tiempo,'E puerto',np.linalg.norm(salida[0])**2,
              'E otros',np.linalg.norm(salida[1:])**2,'E total',np.linalg.norm(salida)**2,
              'error onda',np.linalg.norm(salida[0,D:]-x))
        assert abs(np.linalg.norm(salida)**2-1)<1e-10
        if fase and tiempo:assert np.linalg.norm(salida[0,D:]-x)<1e-11
