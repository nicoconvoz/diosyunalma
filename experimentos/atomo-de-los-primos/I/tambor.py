"""Ensayo numérico para Nico. Python con numpy, scipy y mpmath."""
import numpy as np
from scipy.signal import find_peaks
from scipy.linalg import eigh_tridiagonal
from scipy.special import digamma
from mpmath import zetazero

def notas(M,mezclar=False):
    # Modelo truncado con ventana de Hann en log n y corrección de polos
    sieve=np.ones(M+1,bool)
    sieve[:2]=False
    for n in range(2,int(M**.5)+1):
        if sieve[n]: sieve[n*n::n]=False
    ns=[]; weights=[]
    for p in np.flatnonzero(sieve):
        n=int(p)
        while n<=M:
            ns.append(n); weights.append(np.log(p)/np.sqrt(n)); n*=int(p)
    u=np.log(ns); L=np.log(M)
    w=np.array(weights)*(.5+.5*np.cos(np.pi*u/L))
    if mezclar: np.random.default_rng(42).shuffle(w)
    t=np.arange(10,80,.01)
    a=np.pi/L
    def K(z): return np.sin(L*z)*a*a/(2*np.pi*z*(a*a-z*z))
    d=(digamma(.25+.5j*t).real-np.log(np.pi))/(2*np.pi)+2*K(t+.5j).real
    for i in range(0,len(u),512):
        d-=np.cos(t[:,None]*u[i:i+512])@w[i:i+512]/np.pi
    j=find_peaks(d,prominence=.2*L/(4*np.pi))[0]
    return t[j]+.005*(d[j-1]-d[j+1])/(d[j-1]-2*d[j]+d[j+1])

def cadena(e):
    # Reconstrucción ortogonal con igual peso espectral en la primera posición
    P=np.polynomial.chebyshev.chebvander((2*e-e.min()-e.max())/np.ptp(e),len(e)-1)
    Q=np.linalg.qr(P)[0]
    H=Q.T@(e[:,None]*Q)
    return H.diagonal(),abs(H.diagonal(1))

if __name__=='__main__':
    casos=[(m,False) for m in [59,1000,10000,100000]]+[(100000,True)]
    pred=[notas(*c) for c in casos]
    ref=np.array([float(zetazero(i).imag) for i in range(1,22)])
    for c,e in zip(casos,pred):
        print(c,len(e),e[:3].round(5))
        if len(e)==21:
            print('RMS por decena',np.sqrt(np.mean((e-ref)[:20].reshape(2,10)**2,axis=1)))
    e=pred[3]
    b,g=cadena(e)
    r=eigh_tridiagonal(b,g,eigvals_only=True)
    print('Error máximo de síntesis',max(abs(r-e)))
    print('Error máximo frente a referencia',max(abs(r-ref)))
    print('Separación mínima',min(np.diff(r)))
    np.savetxt('cadena.csv',np.c_[b,np.r_[g,0],r,ref],delimiter=',',header='diagonal,enlace_siguiente,nivel_ordenado,referencia',comments='')
    import mpmath as mp
    print('Conteo esperado',mp.nzeros(80)-mp.nzeros(10))
    print('Desvío global',np.sqrt(np.mean((r-ref)**2)))
    print('Cota de cambio por tolerancia relativa 0.1%',.001*max(b+np.r_[0,g]+np.r_[g,0]))
    print('Control con coeficientes redondeados a 6 decimales',max(abs(eigh_tridiagonal(b.round(6),g.round(6),eigvals_only=True)-ref)))

def escuchar(anclas,enlaces,T,dt=.02):
    # Desplazamiento inicial de una sola masa. Velocidad inicial nula.
    n=round(T/dt)
    q=np.zeros(len(anclas)); q[0]=1
    def fuerza(q):
        f=-anclas*q
        df=enlaces*np.diff(q)
        f[:-1]+=df; f[1:]-=df
        return f
    prev=q+.5*dt**2*fuerza(q)
    y=np.empty(n)
    for i in range(n):
        y[i]=q[0]
        prev,q=q,2*q-prev+dt**2*fuerza(q)
    amp=np.abs(np.fft.rfft(y*np.hanning(n),n*8))
    j=find_peaks(amp,prominence=.1*amp.max())[0]
    frac=.5*(amp[j-1]-amp[j+1])/(amp[j-1]-2*amp[j]+amp[j+1])
    # Inversión de la dispersión temporal del esquema de diferencias centrales
    return (2*np.sin(np.pi*(j+frac)/(8*n))/dt)**2

if __name__=='__main__':
    g=np.r_[g,0]
    anclas=b-g-np.roll(g,1)
    assert min(anclas)>0 and min(g[:-1])>0
    np.savetxt('resortes.csv',np.c_[np.arange(1,22),np.ones(21),anclas,g],
               delimiter=',',header='sitio,masa,rigidez_al_soporte,rigidez_al_siguiente',comments='')
    print('Menor anclaje',min(anclas))
    for T in (32,64,128,256,512):
        o=escuchar(anclas,g[:-1],T)
        print('Escucha',T,len(o),'error max',max(abs(o-ref)) if len(o)==len(ref) else '-')
    np.savetxt('eco.csv',np.c_[r,o,ref,o-ref],delimiter=',',header='nivel,eco_largo,referencia,error',comments='')
    print('Error eco frente a cadena',max(abs(o-r)))
    gen=np.random.default_rng(20261222)
    for eps in [.001,.01]:
        peor=0
        for i in range(1000):
            aa=anclas*(1+gen.uniform(-eps,eps,21))
            gg=g*(1+gen.uniform(-eps,eps,21)); bb=aa+gg+np.roll(gg,1)
            rr=eigh_tridiagonal(bb,-gg[:-1],eigvals_only=True)
            peor=max(peor,max(abs(rr-ref)))
        print('Rigideces perturbadas',eps,'Peor error en 1000 ensayos',peor)
