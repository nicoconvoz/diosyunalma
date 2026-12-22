from circuito import *
from scipy.integrate import solve_ivp
C=np.full(n,C0); R=L0*2*np.pi*7000/100
y,z=pulso(C,L0,R)
def derivada(t,x):
    return np.r_[-B@x[n:]/C,(B.T@x[:n]-R*x[n:])/L0]
r=solve_ivp(derivada,[0,t[-1]],np.r_[1,np.zeros(n+len(R)-1)],t_eval=t,method='DOP853',rtol=1e-10,atol=1e-12)
print(max(abs(r.y[0]-y)))
