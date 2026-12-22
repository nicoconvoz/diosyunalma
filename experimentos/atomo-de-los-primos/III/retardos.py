"""Retardos y ganancias fijos. Requiere puente.py y deteccion.csv para la comparación final."""
from puente import *
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
from math import comb
def red(N,M,control=False):
    j=np.arange(1,N+M+1)
    p=np.array([comb(M,k)/2**M for k in range(M+1)])
    a=(-1.)**(j-1)/np.sqrt(j)*np.r_[np.ones(N),np.cumsum(p[::-1])[::-1][1:]]
    if control:a=np.random.default_rng(1222).permutation(a)
    return np.log(j),a
def bound(N,M,T):
    if not M:return np.nan
    b=N+1
    return np.prod(np.hypot(.5+np.arange(M),T)/(2*b))*(1+b/(M-.5))/np.sqrt(b)
def scan(N,M,start,stop,control=False):
    u,a=red(N,M,control)
    def y(t):return abs(a@np.exp(-1j*t*u))**2
    g=np.linspace(start,stop,(stop-start)*20+1)
    js=find_peaks(-np.array([y(t) for t in g]))[0]
    ans=[]
    for j in js:
        r=minimize_scalar(y,bracket=g[j-1:j+2],method='brent',tol=1e-14)
        if r.fun<1e-8:ans.append(r.x)
    return np.array(ans),len(js)
if __name__=='__main__':
    cases=[(160,0,False),(160,48,False),(160,48,True)]
    found=[scan(n,k,10,200,c) for n,k,c in cases]
    ref=np.loadtxt('deteccion.csv',delimiter=',',skiprows=1)[:79,4]
    for (n,k,c),(hits,count) in zip(cases,found):
        print(n,k,c,'mínimos',count,'bajo umbral',len(hits),'error max',max(abs(hits-ref)) if len(hits)==len(ref) else '-', 'cota amplitud sin permutar',bound(n,k,200) if not c else '-')
    u,a=red(160,48)
    np.savetxt('ramas.csv',np.c_[np.arange(1,len(a)+1),u,a],delimiter=',',header='j,retardo_normalizado,ganancia',comments='')
    np.savetxt('notas.csv',np.c_[found[1][0],ref,found[1][0]-ref],delimiter=',',header='valle,referencia,error',comments='')
