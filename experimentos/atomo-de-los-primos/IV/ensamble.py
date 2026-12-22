"""Átomo IV. 427 secciones conectadas por una línea de transporte abierta.
Python 3, numpy, scipy. Todas las escalas son adimensionales.
"""
import os
for key in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:os.environ[key]='1'
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
import csv
os.chdir(Path(__file__).resolve().parent)

def piezas():
    # Convención de cmd/vinculo del laboratorio. Sin datos espectrales externos.
    for p in range(5,3001):
        if p==31 or any(p%d==0 for d in range(2,int(p**.5)+1)):continue
        a=-sum({0:0,1:1,p-1:-1}[pow((x**3+x+1)%p,(p-1)//2,p)] for x in range(p))
        M=np.array([[0,-p],[1,a]],dtype=np.int64)
        G=np.array([[2,a],[a,2*p]],dtype=np.int64)
        assert 4*p>a*a and np.array_equal(M.T@G@M,p*G)
        yield p,a

p,a=np.array(list(piezas())).T
r=p**(-.5); k=np.sqrt(1-r*r); L=np.log(p)
z=(a+1j*np.sqrt(4*p-a*a))/(2*np.sqrt(p))
def transfer(w,r=r):
    return (r-w)/(1-r*w)

def corto():
    x=np.zeros(len(p),complex); err=0.; salida=0.; vistos=np.zeros(len(p))
    for j in range(128):
        u=complex(j==0)
        for i in range(len(p)):
            u,x[i]=r[i]*u-k[i]*x[i],z[i]*(k[i]*u+r[i]*x[i])
        salida+=abs(u)**2;vistos=np.maximum(vistos,abs(x))
        err=max(err,abs(salida+np.vdot(x,x).real-1))
    print('128 rondas iguales: error máximo',err,'sitios activados >1e-8',sum(vistos>1e-8))

def viaje(res):
    # Cada retardo se redondea al múltiplo más cercano de 1/res.
    d=np.rint(L*res).astype(int); N=int(np.ceil(1.5*d.sum()))
    u=np.zeros(N,complex);u[0]=1.;resto=0;err=0;avances=[]
    for i,b in enumerate(d):
        pad=(-N)%b
        blocks=np.pad(u,(0,pad)).reshape(-1,b)
        v=lfilter([1.],[1.,-r[i]*z[i]],blocks,axis=0).ravel()[:N]
        x=z[i]*k[i]*v
        resto+=np.vdot(x[-b:],x[-b:]).real
        u=r[i]*u;u[b:]-=k[i]*x[:-b]
        E=np.vdot(u,u).real;err=max(err,abs(E+resto-1))
        if i in (0,9,99,len(p)-1):
            avances.append([i+1,*np.searchsorted(np.cumsum(abs(u)**2),[.1,.5,.9])/res])
    print('pasos/unidad',res,'error máx balance por sección',err,'salida',E,'en vuelo',resto,'cuantiles de llegada',avances[-1])
    np.savetxt('pulso%d.csv'%res,np.c_[np.arange(N)/res,abs(u)**2],delimiter=',',header='tiempo,energia_salida',comments='')
    return avances

def tonos():
    t=np.linspace(0,200,4001); w=z*np.exp(-1j*t[:,None]*L)
    h=transfer(w)
    total=h.prod(axis=1)
    # d log H / dt = H'/H. Retardo de grupo = -Im de la derivada.
    dg=(-(1-r*r)*(-1j*L*w)/((1-r*w)*(r-w))).sum(axis=1)
    delay=-dg.imag
    pulse=np.ones_like(w); approx=np.zeros_like(t)+L.sum()
    for m in range(1,49):
        pulse*=r*w
        approx+=2*(pulse.real@L)
    print('módulo error máx',np.max(abs(abs(total)-1)),'retardo min/max',delay.min(),delay.max(),'fondo',L.sum(),'error serie/fondo',max(abs(delay-approx))/L.sum())
    print('fundamentales sin fase extra',sum(abs(z-1)<1e-10),'de',len(p),'error RMS de fase en círculo',np.sqrt(np.mean(abs(z-1)**2)))
    np.savetxt('barrido.csv',np.c_[t,abs(total),delay,approx],delimiter=',',header='t,modulo,retardo,serie48',comments='')

def control():
    # Dos fases independientes sobre el toro. Período mixto log(5)+log(7).
    v=np.exp(-2j*np.pi*np.arange(256)/256)
    w1=z[0]*v[:,None]; w2=z[1]*v[None,:]
    H=transfer(w1,r[0])*transfer(w2,r[1])
    D=sum(L[i]*(1-r[i]**2)/abs(1-r[i]*w)**2 for i,w in enumerate([w1,w2]))
    F=lambda x:np.fft.ifft2(x)
    for label,data in [('salida directa',H),('retardo abierto',D),('retardo con retorno 1/3',D*((1-1/9)/abs(1-H/3)**2))]:
        print(label,'mixto (1,1)',abs(F(data)[1,1]),'puro (1,0)',abs(F(data)[1,0]))
    assert abs(F(D)[1,1])<1e-10 and abs(F(H)[1,1])>.5

if __name__=='__main__':
    print('piezas',len(p),'p=101 a=',a[p==101], 'identidades locales exactas',len(p))
    with open('piezas.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['p','a','retardo','angulo','r','k'])
        wr.writerows(zip(p,a,L,np.angle(z),r,k))
    corto();tonos();control()
    for res in [16,32]:avance=viaje(res)
    print('llegadas 10/50/90 por ciento',avance)
