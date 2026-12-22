"""Átomo II. Simulación en unidades SI y lectura desde el primer nodo."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import scipy.linalg as la
from scipy.signal import find_peaks
from pathlib import Path
import csv
os.chdir(Path(__file__).resolve().parent)
_,_,a,g=np.loadtxt('resortes.csv',delimiter=',',skiprows=1).T
n=len(a)
f0=1000.; C0=1e-7; fs=24000.; N=720; ruido=1e-4
L0=1/((2*np.pi*f0)**2*C0*np.r_[a,g[:-1]])
B=np.c_[np.eye(n),np.diff(np.eye(n),axis=0).T]
obj=f0*np.sqrt(np.loadtxt('eco.csv',delimiter=',',skiprows=1)[:,2])
t=np.arange(N)/fs
def fabricar(Q,tol,rng):
    C=C0*(1+rng.uniform(-tol,tol,n))
    L=L0*(1+rng.uniform(-tol,tol,len(L0)))
    R=L0*2*np.pi*7000/Q*(1+rng.uniform(-.2,.2,len(L)))
    return C,L,R

def pulso(C,L,R,corte=None):
    mask=np.arange(len(L))!=(-1 if corte is None else n+corte-1)
    b=B[:,mask]
    # Estado en coordenadas de energía sqrt(C)V, sqrt(L)I
    D=b/np.sqrt(C[:,None]*L[mask])
    A=np.block([[np.zeros((n,n)),-D],[D.T,-np.diag(R[mask]/L[mask])]])
    z,U=la.eig(A)
    v=U[0]*la.inv(U)[:,0]
    y=(v@np.exp(z[:,None]*t)).real
    return y,np.sort(z.imag[z.imag>1]/(2*np.pi))

def fft(y):
    m=8192
    h=np.abs(np.fft.rfft(y*np.hanning(len(y)),m))
    p=find_peaks(h,prominence=.05*h.max())[0]
    f=p*fs/m
    return f[(f>3000)&(f<9500)]

def lapiz(y):
    # Lápiz matricial reducido por SVD. No recibe frecuencias ni número de modos.
    H=np.lib.stride_tricks.sliding_window_view(y,193).T
    u,s,v=la.svd(H[:-1],full_matrices=False)
    r=np.count_nonzero(s>4*np.median(s))
    if not r:return np.empty(0)
    Z=(u[:,:r].T@H[1:]@v[:r].T)/s[:r]
    z=la.eigvals(Z)
    f=np.angle(z)*fs/(2*np.pi)
    return np.sort(f[(f>3000)&(f<9500)&(abs(z)<=1.00001)])

def error(f,ref):
    return np.max(abs(f/ref-1))*100 if len(f)==len(ref) else np.inf

def netlist():
    lines=['Atomo II - pulso libre desde el nodo 1, Q nominal 100 a 7 kHz']
    for j in range(1,n+1):
        lines.append(f'C{j} {j} 0 {C0} IC={int(j==1)}')
    for k,l in enumerate(L0):
        i,j=(k+1,0) if k<n else (k-n+1,k-n+2)
        lines.extend([f'R{k+1} {i} x{k} {l*2*np.pi*7000/100:.12g}',f'L{k+1} x{k} {j} {l:.12g} IC=0'])
    lines+=['.tran 1u 30m 0 1u uic','.print tran v(1)','.end']
    Path('atomo.cir').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':
    print('L mH',L0.min()*1000,L0.max()*1000,'f min max y separación',obj[0],obj[-1],min(np.diff(obj)))
    netlist()
    ideal=np.sqrt(la.eigvalsh((B/L0)@B.T/C0))/(2*np.pi)
    print('Error ideal Hz',max(abs(ideal-obj)))
    rng=np.random.default_rng(521)
    with open('ensayos.csv','w') as file:
        w=csv.writer(file)
        w.writerow(['Q','tolerancia','ensayo','n_fft','n_lapiz','error_fft_pct','error_lapiz_pct','desafinacion_pct','error_total_pct'])
        for Q,tol in [(25,.001),(50,.001),(100,.001),(200,.001),(400,.001),(100,.01)]:
            rows=[]
            for j in range(100):
                c=fabricar(Q,tol,rng)
                y,verdad=pulso(*c)
                y+=rng.normal(0,ruido,N)
                h=fft(y); p=lapiz(y)
                row=[len(h),len(p),error(h,verdad),error(p,verdad),error(verdad,obj),error(p,obj)]
                w.writerow([Q,tol,j]+row);rows.append(row)
                if Q==100 and tol==.001 and j==0:
                    np.savetxt('pulso.csv',np.c_[t,y],delimiter=',',header='tiempo_s,voltaje_V',comments='')
                    print('controles',[len(lapiz(pulso(*c,corte=k)[0]+rng.normal(0,ruido,N))) for k in (1,7,12,18)],len(lapiz(rng.normal(0,ruido,N))))
            x=np.array(rows)
            print(Q,tol,'medianas conteo',np.median(x[:,:2],axis=0),'éxitos <=0.25%',(x[:,2:]<=.25).sum(axis=0),'medianas %',np.median(x[:,2:],axis=0),flush=True)
