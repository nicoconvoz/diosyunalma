"""Ensayo de respuesta en frecuencia. Sin rotación de Hardy ni lista de notas en el detector."""
from puente import *
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks

def escuchar(n,control=False,corregir=True):
    L=np.log(np.arange(1,n+1)); a=np.exp(-.5*L)
    if control: a=np.random.default_rng(1222).permutation(a)
    def potencia(t):
        x=t/n; s=.5+1j*t
        z=a@np.exp(-1j*t*L)
        if corregir:
            J1=-1/x**2+.25/np.sin(x/2)**2
            J2=2/x**3-.25*np.cos(x/2)/np.sin(x/2)**3
            z+=np.exp(-s*L[-1])*(1/np.expm1(1j*x)+n*(1/(s-1)-1/(1j*t))+(.5*J1+.5*x*J2)/n)
        return abs(z)**2
    grid=np.linspace(10,200,3801)
    val=np.array([potencia(t) for t in grid])
    cand=find_peaks(-val)[0]; hits=[]
    for j in cand:
        r=minimize_scalar(potencia,bracket=grid[j-1:j+2],method='brent',tol=1e-13)
        if r.fun<1e-8:hits.append(r.x)
    return np.array(hits),len(cand)
if __name__=='__main__':
    cases=[(64,False,True),(128,False,True),(128,True,True),(128,False,False)]
    predictions=[escuchar(*c) for c in cases]
    ref=np.loadtxt('deteccion.csv',delimiter=',',skiprows=1)[:79,4]
    for c,(hits,num) in zip(cases,predictions):
        print(c,'mínimos',num,'bajo umbral',len(hits),'peor error',max(abs(hits-ref)) if len(hits)==len(ref) else '-')
    np.savetxt('valles.csv',np.c_[ref,predictions[0][0],predictions[1][0]],delimiter=',',header='referencia,n64,n128',comments='')
