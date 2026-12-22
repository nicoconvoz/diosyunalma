"""Curva Madre. Requiere mpmath, NumPy y SciPy."""
import csv, mpmath as m
import numpy as np
from scipy.special import loggamma
from scipy.optimize import brentq
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
m.mp.dps=50
def medir(n,t,sig):
    s=sig+1j*t
    x=t/n
    q=2*m.pi-x
    J=lambda u:1/u-m.cot(u/2)/2
    A=sig*m.diff(J,x)+x*m.diff(J,x,2)/2
    P=m.power(n,-s)
    TM=P/m.expm1(1j*x)
    D1=P*n*(1/(s-1)-1/(1j*t))
    D2=P*sig/(12*n)
    T=m.zeta(s,n+1)
    I=lambda k:m.factorial(k)*m.zeta(k+1)/q**(k+1)
    B=m.power(n,-sig-2)*((sig**2+sig)*I(2)+(sig+m.mpf(2)/3)*x*I(3)+x**2/4*I(4))
    old=abs(T-TM-D1-D2)
    new=abs(T-TM-D1-P*A/n)
    return [float(v) for v in [n,t,sig,x,old,new,B,new/B,old/new]]
def detector(n,lo,hi):
    # Ninguna altura de referencia entra al detector
    L=np.log(np.arange(1,n+1))
    def Z(t):
        s=.5+1j*t
        x=t/n
        J1=-1/x**2+.25/np.sin(x/2)**2
        J2=2/x**3-.25*np.cos(x/2)/np.sin(x/2)**3
        a=.5*J1+.5*x*J2
        T=np.exp(-s*L[-1])*(1/np.expm1(1j*x)+n*(1/(s-1)-1/(1j*t))+a/n)
        phase=loggamma(s/2).imag-t*np.log(np.pi)/2
        return ((np.exp(-s*L).sum()+T)*np.exp(1j*phase)).real
    g=np.linspace(lo,hi,round((hi-lo)*20)+1)
    v=np.array([Z(t) for t in g])
    return np.array([brentq(Z,g[j],g[j+1]) for j in np.flatnonzero(v[1:]*v[:-1]<0)])
if __name__=='__main__':
    ns=(64,128)
    tests={(n,l,h):detector(n,l,h) for n in ns for l,h in [(10,80),(80,200)]}
    rows=[medir(n,m.mpf(x)*n,m.mpf(sig)) for n in [1,4,16,64,256,1024] for sig in ['0.1','0.3','0.5','0.7','0.9'] for x in ['0.01','0.1','0.5','1','2','3','4','5','6','6.25']]
    print('Tests, peor cociente, mejora mediana',len(rows),max(r[7] for r in rows),np.median([r[8] for r in rows]))
    for n in [2000,1000,500,250]:
        row=medir(n,m.mpf(1000),m.mpf('.5'))
        rows.append(row);print(row)
    np.savetxt('cota.csv',rows,delimiter=',',header='n,t,sigma,theta,error_anterior,error_nuevo,cota,cociente,mejora',comments='')
    m.mp.dps=25
    refs=[float(m.im(m.zetazero(k))) for k in range(1,int(m.nzeros(200))+1)]
    with open('deteccion.csv','w') as file:
        w=csv.writer(file);w.writerow(['n','inicio','fin','detectado','referencia','error'])
        for (n,l,h),v in tests.items():
            ref=np.array([r for r in refs if l<r<h])
            print(n,l,h,len(v),len(ref),max(abs(v-ref)) if len(v)==len(ref) else None)
            if len(v)==len(ref):
                for r,p in zip(ref,v):w.writerow([n,l,h,p,r,p-r])
