"""Segunda prueba exploratoria, posterior a observar las fases de la primera."""
import ensamble as E
from ensamble import np,p,a,L,r,z,transfer
from scipy.optimize import brentq

def eco(s):
    return (s*np.conjugate(s))
def factor(t,u):
    w=u*np.exp(-1j*t*L)
    return np.prod(transfer(w))
def prueba():
    u=eco(z)
    print('desvío UJUJ',max(abs(u-1)))
    t=np.linspace(0,200,4001)
    # Producto de Euler finito sobre estas piezas y suma de la respuesta medida.
    Z=np.ones(len(t),complex); H=Z.copy()
    for v,l,h in zip(u,L,r):
        w=np.exp(-1j*t*l)
        Z/=(1-h*w)
        H*=transfer(w*v,h)
    ref=(-1)**len(p)*np.exp(-1j*t*L.sum())*Z/Z.conjugate()
    print('error máx contra cociente Euler',max(abs(H-ref)))
    print('error máx al permutar ángulos',max(abs(u-eco(np.random.default_rng(44).permutation(z)))))
    # Cierre de la línea mediante una condición de fase global.
    # H=1 implica fase igual a 2 pi entero. El retardo es estrictamente positivo.
    def fase(t):
        return len(p)*np.pi-t*L.sum()-2*np.angle(1-r*np.exp(-1j*t*L)).sum()
    lo,hi=10.,80.
    count=lambda b,c: int(np.floor(fase(b)/(2*np.pi))-np.floor(fase(c)/(2*np.pi)))
    print('modos en (10,80]',count(lo,hi))
    print('modos por ventana de 10',[count(j,j+10) for j in range(10,80,10)])
    vals=[]
    for j in range(5):
        k=int(np.floor(fase(lo)/(2*np.pi)))-j
        w=brentq(lambda t:fase(t)-2*np.pi*k,lo,hi,xtol=1e-14)
        vals.append(w)
        assert abs(factor(w,u)-1)<1e-8
    print('primeros cinco',vals)
    print('mínimo teórico de retardo',sum(L*(1-r)/(1+r)))
    print('retardo total 16,32,64,128',[np.rint(L*d).sum()/d for d in [16,32,64,128]])
    np.savetxt('espejo.csv',np.c_[t,np.angle(H),np.angle(ref),abs(H-ref)],delimiter=',',header='t,fase,cociente_fase,error',comments='')
if __name__=='__main__':prueba()
