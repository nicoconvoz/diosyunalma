from ensamble import *
def fase(t,s):
    return len(p)*np.pi+np.angle(s).sum()-t*L.sum()-2*np.angle(1-r*s*np.exp(-1j*t*L)).sum()
def cuenta(s):
    return int(np.floor(fase(10,s)/(2*np.pi))-np.floor(fase(80,s)/(2*np.pi)))
print("Modos originales y compensados",cuenta(z),cuenta(np.ones(len(p))))
print("Piso para cualquier fase de cierre",int(np.floor(70*sum(L*(1-r)/(1+r))/(2*np.pi))))
G=np.zeros((len(p),2,2))
G[:,0,0]=1;G[:,1,1]=p;G[:,0,1]=G[:,1,0]=a/2
B=np.zeros_like(G);B[:,0,0]=1; B[:,0,1]=a/2;B[:,1,1]=np.sqrt(p-a*a/4)
U=np.zeros_like(B);U[:,0,1]=-p;U[:,1,0]=1;U[:,1,1]=a;U/=np.sqrt(p[:,None,None])
A=B@U@np.linalg.inv(B)
J=np.diag([1.,-1.])
print("Espejo con bloques reales",np.max(abs(A@J@A@J-np.eye(2))))
print("Mapeo del cuenco",np.max(abs(B.transpose(0,2,1)@B-G)))
# Verificar fase de dos medios recorridos en la red real de dos cuadraturas.
rng=np.random.default_rng(427);x=rng.normal(size=(len(p),2,1))
print("Retorno de dos medios recorridos",np.max(abs(A@J@A@J@x-x)))
print("Sin tabla de ceros en la construcción")
for d in [64,128]:viaje(d)
