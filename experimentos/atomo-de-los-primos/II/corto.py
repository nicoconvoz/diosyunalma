from temprano import *
# Segunda muestra independiente. Acumulación coherente, ruido blanco independiente.
rng=np.random.default_rng(2313)
with open('tempranos.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['ensayo','pulsos','modos','error_lectura_pct','error_total_pct'])
    for j in range(100):
        y,z=pulso(*fabricar(25,.001,rng))
        noises=rng.normal(0,ruido,(256,N))
        for m in (1,4,16,64,256):
            v=(y+noises[:m].mean(axis=0))[:240]
            p=lapiz(v)
            w.writerow([j,m,len(p),error(p,z),error(p,obj)])
data=np.loadtxt('tempranos.csv',skiprows=1,delimiter=',')
for m in np.unique(data[:,1]):
    x=data[data[:,1]==m]
    print(m,np.median(x[:,2]),(x[:,3]<=.25).sum(),(x[:,4]<=.25).sum())
